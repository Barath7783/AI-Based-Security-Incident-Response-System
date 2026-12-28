import streamlit as st
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from config import MODEL_DIR, DATA_DIR


# ==================================================
# FILE PATHS
# ==================================================

THREAT_MODEL = MODEL_DIR / "threat_classifier.pkl"
SEVERITY_MODEL = MODEL_DIR / "severity_model.pkl"
VECTORIZER = MODEL_DIR / "vectorizer.pkl"

DATASET = DATA_DIR / "incident_dataset.csv"


# ==================================================
# FEATURES
# ==================================================

NUMERIC_FEATURES = [
    "failed_logins",
    "request_count",
    "suspicious_score",
    "port"
]

TEXT_FEATURE = "log_text"

REQUIRED_COLUMNS = (
    NUMERIC_FEATURES
    + [
        TEXT_FEATURE,
        "threat_type",
        "severity"
    ]
)


# ==================================================
# LOAD DATASET
# ==================================================

def _load_dataset():

    if not DATASET.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET}"
        )

    df = pd.read_csv(DATASET)

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing dataset columns: {missing}"
        )

    df = df.dropna(
        subset=["threat_type", "severity"]
    ).copy()

    if df.empty:
        raise ValueError("Dataset is empty.")

    for col in NUMERIC_FEATURES:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    df[TEXT_FEATURE] = (
        df[TEXT_FEATURE]
        .fillna("")
        .astype(str)
    )

    return df


# ==================================================
# BUILD ML PIPELINE
# ==================================================

def _build_pipeline():

    numeric_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="median")
        ),
        (
            "scaler",
            StandardScaler()
        )
    ])

    text_pipeline = Pipeline([
        (
            "vectorizer",
            TfidfVectorizer(
                max_features=500,
                ngram_range=(1, 2)
            )
        )
    ])

    preprocessing = ColumnTransformer([
        (
            "numeric",
            numeric_pipeline,
            NUMERIC_FEATURES
        ),
        (
            "text",
            text_pipeline,
            TEXT_FEATURE
        )
    ])

    classifier = RandomForestClassifier(
        n_estimators=150,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )

    return Pipeline([
        ("preprocessing", preprocessing),
        ("classifier", classifier)
    ])


# ==================================================
# TRAIN MODELS
# ==================================================

def _train_models():

    df = _load_dataset()

    X = df[NUMERIC_FEATURES + [TEXT_FEATURE]]

    y_threat = df["threat_type"].astype(str)
    y_severity = df["severity"].astype(str)

    if y_threat.nunique() < 2:
        raise ValueError(
            "Threat dataset needs at least 2 classes."
        )

    if y_severity.nunique() < 2:
        raise ValueError(
            "Severity dataset needs at least 2 classes."
        )

    # Train threat classifier
    threat_model = _build_pipeline()
    threat_model.fit(X, y_threat)

    # Train severity classifier
    severity_model = _build_pipeline()
    severity_model.fit(X, y_severity)

    MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save threat model
    joblib.dump(
        threat_model,
        THREAT_MODEL
    )

    # Save severity model
    joblib.dump(
        severity_model,
        SEVERITY_MODEL
    )

    # Save fitted TF-IDF vectorizer
    vectorizer = (
        threat_model
        .named_steps["preprocessing"]
        .named_transformers_["text"]
        .named_steps["vectorizer"]
    )

    joblib.dump(
        vectorizer,
        VECTORIZER
    )

    print("Models trained and saved successfully.")

    return True


# ==================================================
# CHECK MODEL FILES
# ==================================================

def _ensure_models():

    files = [
        THREAT_MODEL,
        SEVERITY_MODEL,
        VECTORIZER
    ]

    if not all(path.exists() for path in files):

        print("Training missing ML models...")

        _train_models()


# ==================================================
# LOAD MODEL
# ==================================================

def _load_model(path):

    _ensure_models()

    return joblib.load(path)


# ==================================================
# PREPARE INPUT
# ==================================================

def _prepare_input(log: dict):

    data = {}

    for feature in NUMERIC_FEATURES:

        try:
            data[feature] = float(
                log.get(feature, 0)
            )

        except (TypeError, ValueError):
            raise ValueError(
                f"Invalid numeric feature: {feature}"
            )

    data[TEXT_FEATURE] = str(
        log.get("log_text", "")
    )

    return pd.DataFrame([data])


# ==================================================
# THREAT PREDICTION
# ==================================================

def predict_threat(log: dict):

    model = _load_model(THREAT_MODEL)

    X = _prepare_input(log)

    prediction = model.predict(X)[0]

    probabilities = model.predict_proba(X)[0]

    confidence = float(max(probabilities))

    return str(prediction), confidence


# ==================================================
# SEVERITY PREDICTION
# ==================================================

def predict_severity(log: dict):

    model = _load_model(SEVERITY_MODEL)

    X = _prepare_input(log)

    prediction = model.predict(X)[0]

    return str(prediction)


# ==================================================
# MODEL EVALUATION
# ==================================================

def evaluate_models():

    df = _load_dataset()

    X = df[NUMERIC_FEATURES + [TEXT_FEATURE]]

    results = {}

    for name, target in [
        ("Threat", "threat_type"),
        ("Severity", "severity")
    ]:

        y = df[target].astype(str)

        if y.nunique() < 2:
            results[name] = None
            continue

        counts = y.value_counts()

        stratify = (
            y if counts.min() >= 2 else None
        )

        X_train, X_test, y_train, y_test = (
            train_test_split(
                X,
                y,
                test_size=0.2,
                random_state=42,
                stratify=stratify
            )
        )

        model = _build_pipeline()

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        results[name] = float(
            accuracy_score(y_test, predictions)
        )

    return results


# ==================================================
# END OF CLASSIFIER
# ==================================================
