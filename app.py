import streamlit as st

from database.connection import init_db

from ui_pages.dashboard import show_dashboard
from ui_pages.incidents import show_incidents
from ui_pages.alerts import show_alerts
from ui_pages.response import show_response
from ui_pages.reports import show_reports
from ui_pages.settings import show_settings


# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="AI Security Incident Response",
    page_icon="🛡️",
    layout="wide"
)


# --------------------------------
# Initialize Database
# --------------------------------

init_db()


# --------------------------------
# Sidebar
# --------------------------------

st.sidebar.title("🛡️ Security IR System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Incidents",
        "Alerts",
        "Response",
        "Reports",
        "Settings"
    ]
)


# --------------------------------
# Page Navigation
# --------------------------------

if page == "Dashboard":
    show_dashboard()

elif page == "Incidents":
    show_incidents()

elif page == "Alerts":
    show_alerts()

elif page == "Response":
    show_response()

elif page == "Reports":
    show_reports()

elif page == "Settings":
    show_settings()