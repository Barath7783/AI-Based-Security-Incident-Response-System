from utils.classifier import predict_threat, predict_severity

def test_prediction():
    log = {
        "failed_logins": 25,
        "request_count": 100,
        "suspicious_score": 0.8,
        "port": 22,
    }
    threat, confidence = predict_threat(log)
    severity = predict_severity(log)

    assert isinstance(threat, str)
    assert 0 <= confidence <= 1
    assert severity in {"Low", "Medium", "High", "Critical"}
