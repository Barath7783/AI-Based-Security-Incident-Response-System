import streamlit as st
import pandas as pd
from services.incident_service import get_incidents, update_status

def show_incidents():
    st.title("🚨 Incidents")
    incidents = get_incidents()
    if not incidents:
        st.info("No incidents available.")
        return

    df = pd.DataFrame(incidents)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.subheader("Update Incident Status")
    incident_id = st.number_input("Incident ID", min_value=1, step=1)
    status = st.selectbox("New Status", ["Open", "Investigating", "Resolved"])
    if st.button("Update Status"):
        update_status(int(incident_id), status)
        st.success("Incident status updated.")
