from flask import Flask, render_template, request
import joblib
import pandas as pd
from feature_extraction import extract_features, normalize_url

app = Flask(__name__)

# Load trained model
model = joblib.load("ensemble_phishing_detector.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    url = request.form.get("url")
    if not url:
        return render_template("index.html", prediction_text="⚠️ Please enter a URL")

    try:
        # Normalize URL and extract features
        url = normalize_url(url)
        features_dict = extract_features(url)
        features_df = pd.DataFrame([features_dict])

        # Ensure DataFrame has exact columns and order expected by the model
        model_features = model.feature_names_in_  # scikit-learn saved feature names
        for col in model_features:
            if col not in features_df.columns:
                features_df[col] = 0.0  # fallback if missing
        features_df = features_df[model_features]  # reorder to match model exactly

        # Make prediction
        prediction = model.predict(features_df)[0]

        # Optional: confidence
        if hasattr(model, "predict_proba"):
            confidence = model.predict_proba(features_df)[0][prediction] * 100
            confidence_text = f" (Confidence: {confidence:.2f}%)"
        else:
            confidence_text = ""

        result = "⚠️ Phishing Website" if prediction == 1 else "✅ Legitimate Website"
        return render_template("index.html", prediction_text=result + confidence_text)

    except Exception as e:
        return render_template("index.html", prediction_text=f"⚠️ Error processing URL: {e}")

if __name__ == "__main__":
    app.run(debug=True)