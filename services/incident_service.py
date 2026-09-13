from datetime import datetime
from database.connection import get_connection

def create_incident(source_ip, threat_type, severity, confidence, description, recommendation):
    conn = get_connection()
    cur = conn.execute(
        """INSERT INTO incidents
        (timestamp, source_ip, threat_type, severity, confidence, description, recommendation, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, 'Open')""",
        (
            datetime.now().isoformat(timespec="seconds"),
            source_ip,
            threat_type,
            severity,
            float(confidence),
            description,
            recommendation,
        ),
    )
    conn.commit()
    incident_id = cur.lastrowid
    conn.close()
    return incident_id

def get_incidents(status=None):
    conn = get_connection()
    if status:
        rows = conn.execute(
            "SELECT * FROM incidents WHERE status=? ORDER BY id DESC", (status,)
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM incidents ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]

def update_status(incident_id, status):
    conn = get_connection()
    conn.execute("UPDATE incidents SET status=? WHERE id=?", (status, incident_id))
    conn.commit()
    conn.close()

def get_incident(incident_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM incidents WHERE id=?", (incident_id,)).fetchone()
    conn.close()
    return dict(row) if row else None
