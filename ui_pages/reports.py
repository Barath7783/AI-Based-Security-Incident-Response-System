import streamlit as st
from services.incident_service import get_incidents
from services.report_service import build_report

def show_reports():
    st.title("📄 Incident Reports")
    incidents = get_incidents()
    if not incidents:
        st.info("No incidents available.")
        return

    incident_id = st.selectbox("Select Incident", [x["id"] for x in incidents])
    incident = next(x for x in incidents if x["id"] == incident_id)

    report = build_report(incident)
    st.text_area("Generated Report", report, height=420)

    st.download_button(
        "Download Report",
        data=report,
        file_name=f"incident_{incident_id}_report.txt",
        mime="text/plain",
    )
