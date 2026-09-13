import pandas as pd

NUMERIC_COLUMNS = [
    "failed_logins",
    "request_count",
    "suspicious_score",
    "port",
]

def preprocess_log(log: dict) -> pd.DataFrame:
    row = {key: log.get(key, 0) for key in NUMERIC_COLUMNS}
    df = pd.DataFrame([row])
    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    return df
