from services.ai_service import generate_report

def build_report(incident: dict) -> str:
    return generate_report(incident)
