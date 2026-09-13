from utils.classifier import predict_threat, predict_severity

def detect_incident(log: dict):
    threat, confidence = predict_threat(log)
    severity = predict_severity(log)
    return threat, severity, confidence
