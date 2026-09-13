from datetime import datetime

def analyze_incident(threat_type: str, severity: str, source_ip: str, features: dict) -> str:
    """AI-assisted explanation using deterministic security rules.
    This keeps the project runnable without an external LLM/API key.
    """
    reasons = []
    if features.get("failed_logins", 0) >= 10:
        reasons.append("many failed login attempts")
    if features.get("request_count", 0) >= 300:
        reasons.append("high request volume")
    if features.get("suspicious_score", 0) >= 0.7:
        reasons.append("strong suspicious-activity indicators")

    reason_text = ", ".join(reasons) if reasons else "a suspicious activity pattern"
    return (
        f"The system classified activity from {source_ip} as {threat_type} "
        f"with {severity} severity because of {reason_text}. "
        f"Further investigation should focus on the source, affected account/system, "
        f"and related security logs."
    )

def generate_report(incident: dict) -> str:
    return f"""SECURITY INCIDENT REPORT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Incident ID: {incident.get("id", "N/A")}
Timestamp: {incident["timestamp"]}
Source IP: {incident["source_ip"]}
Threat Type: {incident["threat_type"]}
Severity: {incident["severity"]}
Confidence: {incident["confidence"]:.1%}
Status: {incident["status"]}

Analysis:
{incident["description"]}

Recommended Response:
{incident["recommendation"]}
"""
