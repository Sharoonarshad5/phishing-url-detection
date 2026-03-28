# 🚨 Phishing Website Detector (ML + Flask)

A machine learning-based web application that detects whether a given URL is **phishing or legitimate** using URL-based features and an ensemble model.

---

## 📌 Overview

Phishing attacks are one of the most common cybersecurity threats, where malicious websites impersonate legitimate ones to steal sensitive information.

This project provides a **real-time phishing detection system** that:
- Extracts meaningful features from a URL  
- Uses a trained **machine learning model**  
- Displays the result via a **Flask web application**  

Users simply enter a URL and instantly receive a prediction:
- ⚠️ Phishing Website  
- ✅ Legitimate Website  

---

## 🤖 Model Description

The core of this project is an **Ensemble Voting Classifier**, which combines multiple machine learning algorithms such as:

- Random Forest  
- Logistic Regression  
- Decision Trees  

### 🔍 Why Ensemble Learning?
- Improves accuracy by combining multiple models  
- Reduces overfitting  
- Provides more stable predictions  

---

## ⚙️ How It Works

1. **User Input**  
   - User enters a URL in the web interface  

2. **URL Processing**  
   - URL is normalized (adds `http://` if missing)  

3. **Feature Extraction**  
   The system extracts key features such as:
   - URL length  
   - Number of dots, hyphens, special characters  
   - Presence of IP address  
   - Domain length  
   - HTTPS usage  
   - Suspicious keyword count (`login`, `verify`, etc.)  
   - Entropy (randomness of URL)  

4. **Model Prediction**  
   - Features are passed to the trained ML model  
   - Model predicts phishing or legitimate  

5. **Output Display**  
   - Result is shown on the UI with color indication  
   - Optional confidence score is displayed  

---

## 🛠 Technologies Used

### 💻 Machine Learning
- Python  
- scikit-learn (v1.6.1)  
- pandas  
- numpy  
- joblib  

### 🌐 Web Development
- Flask  
- HTML  
- CSS  
- JavaScript (optional enhancements)  

### 🔍 Feature Extraction
- tldextract (domain parsing)  
- regex (pattern matching)  
- math (entropy calculation)  

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/phishing-detector.git
cd phishing-detector