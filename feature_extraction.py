# feature_extraction.py
import re
import math
import collections
import tldextract
from urllib.parse import urlparse

# Suspicious keywords commonly seen in phishing URLs
SUSPICIOUS_WORDS = ['login', 'verify', 'secure', 'update', 'account', 'bank', 'confirm', 'password']

def url_entropy(url: str) -> float:
    """Compute Shannon entropy of the URL"""
    if not url:
        return 0.0
    counts = collections.Counter(url)
    total = len(url)
    return -sum((count / total) * math.log2(count / total) for count in counts.values() if count != 0)

def has_ip(url: str) -> float:
    """Return 1 if URL contains an IP address, else 0"""
    return 1.0 if re.search(r'\b\d{1,3}(?:\.\d{1,3}){3}\b', url) else 0.0

def keyword_count(url: str) -> float:
    """Count number of suspicious keywords present in URL"""
    url_lower = url.lower()
    return float(sum(url_lower.count(word) for word in SUSPICIOUS_WORDS))

def normalize_url(url: str) -> str:
    """Add http scheme if missing"""
    parsed = urlparse(url)
    if not parsed.scheme:
        url = "http://" + url
    return url

def extract_features(url: str) -> dict:
    """Extract numeric features from URL"""
    url = normalize_url(url)
    ext = tldextract.extract(url)
    
    features = {
        "url_length": float(len(url)),
        "num_dots": float(url.count('.')),
        "num_hyphens": float(url.count('-')),
        "num_at": float(url.count('@')),
        "num_question": float(url.count('?')),
        "num_equal": float(url.count('=')),
        "num_slash": float(url.count('/')),
        "num_www": float(url.count('www')),
        "https": 1.0 if "https" in url else 0.0,
        "domain_length": float(len(ext.domain)),
        "entropy": float(url_entropy(url)),
        "has_ip": has_ip(url),
        "keyword_count": keyword_count(url)
    }
    return features