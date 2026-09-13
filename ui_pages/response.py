import streamlit as st
from services.incident_service import get_incidents

def show_response():
    st.title("🛠️ Response Recommendations")
    incidents = get_incidents()
    if not incidents:
        st.info("No incidents available.")
        return

    incident_id = st.selectbox(
        "Select Incident",
        [x["id"] for x in incidents]
    )
    incident = next(x for x in incidents if x["id"] == incident_id)

    st.write(f"### Incident INC-{incident['id']:04d}")
    st.write(f"**Threat:** {incident['threat_type']}")
    st.write(f"**Severity:** {incident['severity']}")
    st.write(f"**Source IP:** {incident['source_ip']}")

    st.subheader("Recommended actions")
    st.code(incident["recommendation"])

    st.warning(
        "This demo provides recommendations only. A security analyst should "
        "validate actions before applying them to a real environment."
    )
