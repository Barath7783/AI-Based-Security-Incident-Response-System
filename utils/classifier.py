from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline

from config import MODEL_DIR, DATA_DIR

THREAT_MODEL = MODEL_DIR / "threat_classifier.pkl"
SEVERITY_MODEL = MODEL_DIR / "severity_model.pkl"
VECTORIZER = MODEL_DIR / "vectorizer.pkl"

FEATURES = [
    "failed_logins",
    "request_count",
    "suspicious_score",
    "port",
]

def _train_models():
    df = pd.read_csv(DATA_DIR / "incident_dataset.csv")
    X = df[FEATURES]
    y_threat = df["threat_type"]
    y_severity = df["severity"]

    threat_model = RandomForestClassifier(
        n_estimators=150, random_state=42, class_weight="balanced"
    )
    threat_model.fit(X, y_threat)

    severity_model = RandomForestClassifier(
        n_estimators=120, random_state=42, class_weight="balanced"
    )
    severity_model.fit(X, y_severity)

    joblib.dump(threat_model, THREAT_MODEL)
    joblib.dump(severity_model, SEVERITY_MODEL)

    texts = df["log_text"].fillna("")
    vectorizer = TfidfVectorizer()
    vectorizer.fit(texts)
    joblib.dump(vectorizer, VECTORIZER)

def _ensure_models():
    if not (THREAT_MODEL.exists() and SEVERITY_MODEL.exists() and VECTORIZER.exists()):
        _train_models()

def predict_threat(log: dict):
    _ensure_models()
    model = joblib.load(THREAT_MODEL)
    X = pd.DataFrame([{f: float(log.get(f, 0)) for f in FEATURES}])
    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]
    confidence = float(max(probabilities))
    return prediction, confidence

def predict_severity(log: dict):
    _ensure_models()
    model = joblib.load(SEVERITY_MODEL)
    X = pd.DataFrame([{f: float(log.get(f, 0)) for f in FEATURES}])
    return model.predict(X)[0]
