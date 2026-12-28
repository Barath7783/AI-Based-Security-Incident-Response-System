import joblib
import pandas as pd
import streamlit as st

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from config import DATA_DIR, MODEL_DIR


# ============================================================
# CONFIGURATION
# ============================================================

THREAT_MODEL = MODEL_DIR / "threat_classifier.pkl"
SEVERITY_MODEL = MODEL_DIR / "severity_model.pkl"
VECTORIZER = MODEL_DIR / "vectorizer.pkl"

DATASET_PATH = DATA_DIR / "incident_dataset.csv"

NUMERIC_FEATURES = [
    "failed_logins",
    "request_count",
    "suspicious_score",
    "port",
]

TEXT_FEATURE = "log_text"

FEATURES = NUMERIC_FEATURES + [
    TEXT_FEATURE
]

REQUIRED_COLUMNS = FEATURES + [
    "threat_type",
    "severity",
]


# ============================================================
# LOAD DATASET
# ============================================================

def _load_dataset():

    if not DATASET_PATH.exists():

        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    df.columns = df.columns.str.strip()

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            f"Missing dataset columns: "
            f"{missing_columns}\n"
            f"Available columns: "
            f"{list(df.columns)}"
        )

    # Convert numeric features
    for feature in NUMERIC_FEATURES:

        df[feature] = pd.to_numeric(
            df[feature],
            errors="coerce",
        )

        if df[feature].isna().all():

            raise ValueError(
                f"No valid numeric values "
                f"in {feature}"
            )

    # Prepare security log text
    df[TEXT_FEATURE] = (
        df[TEXT_FEATURE]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    # Remove missing target values
    df = df.dropna(
        subset=[
            "threat_type",
            "severity",
        ]
    ).copy()

    # Clean target labels
    df["threat_type"] = (
        df["threat_type"]
        .astype(str)
        .str.strip()
    )

    df["severity"] = (
        df["severity"]
        .astype(str)
        .str.strip()
    )

    # Remove empty labels
    df = df[
        (df["threat_type"] != "")
        & (df["severity"] != "")
    ].copy()

    if df.empty:

        raise ValueError(
            "Dataset contains no valid "
            "labelled records."
        )

    if not df[TEXT_FEATURE].ne("").any():

        raise ValueError(
            "Dataset contains no valid "
            "security log text."
        )

    return df


# ============================================================
# BUILD MACHINE LEARNING PIPELINE
# ============================================================

def _build_pipeline():

    # Numeric feature preprocessing
    numeric_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(
                strategy="median"
            ),
        ),
    ])

    # Text feature preprocessing
    text_vectorizer = TfidfVectorizer(
        max_features=500,
        ngram_range=(1, 2),
        token_pattern=r"(?u)\b\w+\b",
    )

    # Combine numeric and text features
    preprocessing = ColumnTransformer(
        transformers=[
            (
                "numeric",
                numeric_pipeline,
                NUMERIC_FEATURES,
            ),
            (
                "text",
                text_vectorizer,
                TEXT_FEATURE,
            ),
        ]
    )

    # Random Forest classifier
    classifier = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced",
        n_jobs=1,
    )

    # Complete ML pipeline
    return Pipeline([
        (
            "preprocessing",
            preprocessing,
        ),
        (
            "classifier",
            classifier,
        ),
    ])


# ============================================================
# TRAIN MACHINE LEARNING MODELS
# ============================================================

def _train_models():

    df = _load_dataset()

    X = df[FEATURES]

    y_threat = df["threat_type"]

    y_severity = df["severity"]

    if y_threat.nunique() < 2:

        raise ValueError(
            "At least two different "
            "threat classes are required."
        )

    if y_severity.nunique() < 2:

        raise ValueError(
            "At least two different "
            "severity classes are required."
        )

    # Threat classification model
    print(
        "Training threat classification model..."
    )

    threat_model = _build_pipeline()

    threat_model.fit(
        X,
        y_threat,
    )

    # Severity prediction model
    print(
        "Training severity prediction model..."
    )

    severity_model = _build_pipeline()

    severity_model.fit(
        X,
        y_severity,
    )

    # Extract fitted TF-IDF vectorizer
    vectorizer = (
        threat_model
        .named_steps["preprocessing"]
        .named_transformers_["text"]
    )

    # Create model directory
    MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Save threat model
    joblib.dump(
        threat_model,
        THREAT_MODEL,
    )

    # Save severity model
    joblib.dump(
        severity_model,
        SEVERITY_MODEL,
    )

    # Save TF-IDF vectorizer
    joblib.dump(
        vectorizer,
        VECTORIZER,
    )

    # Clear cached models after training
    _cached_load_model.clear()

    print("Threat model saved successfully.")

    print("Severity model saved successfully.")

    print("TF-IDF vectorizer saved successfully.")

    return True


# ============================================================
# CHECK MODEL COMPATIBILITY
# ============================================================

def _is_compatible(model):

    # Check whether the model is a pipeline
    if not isinstance(model, Pipeline):

        return False

    # Check preprocessing step
    if "preprocessing" not in model.named_steps:

        return False

    # Check classifier step
    if "classifier" not in model.named_steps:

        return False

    # Check fitted input features
    if not hasattr(model, "feature_names_in_"):

        return False

    # Verify exact feature order
    trained_features = list(
        model.feature_names_in_
    )

    return trained_features == FEATURES


# ============================================================
# CACHED MODEL LOADING
# ============================================================

@st.cache_resource(
    show_spinner=False,
    max_entries=4,
)
def _cached_load_model(
    path,
    modified_time,
):

    return joblib.load(path)


# ============================================================
# AUTOMATIC MODEL INITIALIZATION
# ============================================================

def _ensure_models():

    model_files = [
        THREAT_MODEL,
        SEVERITY_MODEL,
        VECTORIZER,
    ]

    # Train if any model file is missing
    if not all(
        path.exists()
        for path in model_files
    ):

        print("Missing model files detected.")

        print("Training new ML models...")

        _train_models()

        return

    try:

        # Load existing threat model
        threat_model = _cached_load_model(
            THREAT_MODEL,
            THREAT_MODEL.stat().st_mtime_ns,
        )

        # Load existing severity model
        severity_model = _cached_load_model(
            SEVERITY_MODEL,
            SEVERITY_MODEL.stat().st_mtime_ns,
        )

        # Verify compatibility
        compatible = (
            _is_compatible(threat_model)
            and _is_compatible(severity_model)
        )

    except Exception as error:

        print(
            f"Model loading error: {error}"
        )

        compatible = False

    # Retrain incompatible models
    if not compatible:

        print(
            "Old or incompatible "
            "models detected."
        )

        print(
            "Retraining ML models..."
        )

        _train_models()


# ============================================================
# LOAD MODEL
# ============================================================

def _load_model(path):

    _ensure_models()

    return _cached_load_model(
        path,
        path.stat().st_mtime_ns,
    )


# ============================================================
# PREPARE SECURITY LOG INPUT
# ============================================================

def _prepare_input(log: dict):

    if not isinstance(log, dict):

        raise TypeError(
            "Security log must be a dictionary."
        )

    data = {}

    # Prepare numeric features
    for feature in NUMERIC_FEATURES:

        value = log.get(feature, 0)

        if value is None or value == "":

            value = 0

        try:

            value = float(value)

        except (ValueError, TypeError):

            raise ValueError(
                f"Invalid numeric value "
                f"for {feature}: {value}"
            )

        # Reject NaN and infinity
        if (
            not pd.notna(value)
            or value == float("inf")
            or value == float("-inf")
        ):

            raise ValueError(
                f"{feature} must be "
                f"a finite number."
            )

        data[feature] = value

    # Prepare log text
    log_text = log.get(
        TEXT_FEATURE,
        "",
    )

    if log_text is None:

        log_text = ""

    data[TEXT_FEATURE] = str(log_text)

    # Maintain exact training feature order
    return pd.DataFrame(
        [data],
        columns=FEATURES,
    )


# ============================================================
# PREDICT THREAT
# ============================================================

def predict_threat(log: dict):

    model = _load_model(
        THREAT_MODEL
    )

    X = _prepare_input(log)

    # Predict threat class
    prediction = model.predict(X)[0]

    # Calculate model confidence
    probabilities = (
        model.predict_proba(X)[0]
    )

    confidence = float(
        max(probabilities)
    )

    return (
        str(prediction),
        confidence,
    )


# ============================================================
# PREDICT SEVERITY
# ============================================================

def predict_severity(log: dict):

    model = _load_model(
        SEVERITY_MODEL
    )

    X = _prepare_input(log)

    prediction = model.predict(X)[0]

    return str(prediction)


# ============================================================
# EVALUATE MODELS
# ============================================================

def evaluate_models():

    df = _load_dataset()

    X = df[FEATURES]

    results = {}

    targets = {
        "Threat": "threat_type",
        "Severity": "severity",
    }

    for name, target in targets.items():

        y = df[target]

        number_of_classes = y.nunique()

        # Minimum evaluation requirements
        if (
            len(df) < 10
            or number_of_classes < 2
        ):

            results[name] = None

            continue

        test_size = max(
            number_of_classes,
            int(len(df) * 0.20),
        )

        if (
            len(df) - test_size
            < number_of_classes
        ):

            results[name] = None

            continue

        # Use stratification when possible
        counts = y.value_counts()

        can_stratify = (
            counts.min() >= 2
            and test_size >= number_of_classes
            and len(df) - test_size
            >= number_of_classes
        )

        # Split training and testing data
        (
            X_train,
            X_test,
            y_train,
            y_test,
        ) = train_test_split(
            X,
            y,
            test_size=test_size,
            random_state=42,
            stratify=(
                y if can_stratify
                else None
            ),
        )

        # Train independent evaluation model
        model = _build_pipeline()

        model.fit(
            X_train,
            y_train,
        )

        # Predict test data
        predictions = model.predict(
            X_test
        )

        # Calculate accuracy
        accuracy = accuracy_score(
            y_test,
            predictions,
        )

        results[name] = float(
            accuracy
        )

    return results


# ============================================================
# END OF FILE
# ============================================================