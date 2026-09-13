import streamlit as st
import pandas as pd
from services.incident_service import get_incidents

def show_dashboard():
    st.title("🛡️ AI-Based Security Incident Response System")
    st.caption("AI/ML-assisted detection, classification and response recommendations.")

    incidents = get_incidents()
    df = pd.DataFrame(incidents)

    if df.empty:
        st.info("No incidents yet. Open the Alerts page to analyze a security log.")
        return

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Incidents", len(df))
    c2.metric("Critical", int((df["severity"] == "Critical").sum()))
    c3.metric("High", int((df["severity"] == "High").sum()))
    c4.metric("Open", int((df["status"] == "Open").sum()))

    st.subheader("Threat Distribution")
    threat_counts = df["threat_type"].value_counts()
    st.bar_chart(threat_counts)

    st.subheader("Recent Incidents")
    st.dataframe(
        df[["id", "timestamp", "source_ip", "threat_type", "severity", "confidence", "status"]].head(10),
        use_container_width=True,
        hide_index=True,
    )
