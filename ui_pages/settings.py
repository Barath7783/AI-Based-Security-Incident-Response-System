import streamlit as st
from config import APP_NAME, DB_PATH, MODEL_DIR

def show_settings():
    st.title("⚙️ Settings")
    st.write("**Application:**", APP_NAME)
    st.write("**Database:** SQLite")
    st.write("**Database file:**", str(DB_PATH))
    st.write("**ML model directory:**", str(MODEL_DIR))
    st.info(
        "The project trains simple Random Forest models automatically from "
        "the included demo dataset the first time an alert is analyzed."
    )
