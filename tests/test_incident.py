from database.connection import init_db
from services.incident_service import create_incident, get_incident

def test_create_incident():
    init_db()
    incident_id = create_incident(
        "10.0.0.5",
        "Brute Force",
        "High",
        0.95,
        "Repeated failed login attempts.",
        "Review authentication logs."
    )
    incident = get_incident(incident_id)
    assert incident is not None
    assert incident["threat_type"] == "Brute Force"
