
from utils.classifier import (
    predict_threat,
    predict_severity,
    evaluate_models
)


def test_prediction():

    log = {
        "failed_logins": 25,
        "request_count": 100,
        "suspicious_score": 0.8,
        "port": 22,
        "log_text": "Multiple failed SSH login attempts"
    }

    threat, confidence = predict_threat(log)

    severity = predict_severity(log)

    print("\n" + "=" * 45)
    print("AI SECURITY INCIDENT RESPONSE - MODEL TEST")
    print("=" * 45)

    print("Threat:", threat)
    print("Severity:", severity)
    print("Confidence:", f"{confidence:.2%}")

    assert isinstance(threat, str)

    assert 0 <= confidence <= 1

    assert severity in {
        "Low",
        "Medium",
        "High",
        "Critical"
    }


def test_model_evaluation():

    results = evaluate_models()

    print("\nMODEL EVALUATION")
    print("-" * 45)

    for name, accuracy in results.items():

        if accuracy is not None:

            print(
                f"{name} Accuracy: {accuracy:.2%}"
            )

            assert 0 <= accuracy <= 1

        else:

            print(
                f"{name} Accuracy: Not available"
            )

    assert "Threat" in results

    assert "Severity" in results
