RESPONSES = {
    "Brute Force": [
        "Temporarily block or rate-limit the source IP.",
        "Review authentication logs for successful access.",
        "Require stronger authentication for affected accounts."
    ],
    "DDoS": [
        "Enable rate limiting and traffic filtering.",
        "Review firewall and network telemetry.",
        "Escalate to the network/security operations team."
    ],
    "Malware": [
        "Isolate the affected endpoint according to company policy.",
        "Run endpoint malware analysis.",
        "Check for related indicators of compromise."
    ],
    "Phishing": [
        "Quarantine the suspicious message or URL.",
        "Check whether users interacted with the content.",
        "Reset credentials if compromise is suspected."
    ],
    "Port Scan": [
        "Review the destination hosts and ports.",
        "Check firewall and IDS/IPS logs.",
        "Block or rate-limit the source when appropriate."
    ],
    "Unauthorized Access": [
        "Review authentication and privilege logs.",
        "Temporarily disable the affected account if compromise is confirmed.",
        "Investigate accessed resources."
    ],
    "Normal": [
        "No immediate response required.",
        "Continue normal monitoring."
    ],
}

def get_recommendations(threat_type: str) -> list[str]:
    return RESPONSES.get(threat_type, RESPONSES["Normal"])

def recommendations_text(threat_type: str) -> str:
    return "\n".join(f"{i}. {x}" for i, x in enumerate(get_recommendations(threat_type), 1))
