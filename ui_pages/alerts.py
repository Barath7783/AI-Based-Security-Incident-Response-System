import streamlit as st

from services.threat_detection_service import detect_incident
from services.response_service import recommendations_text
from services.ai_service import analyze_incident
from services.incident_service import create_incident


def show_alerts():

    st.title("🔍 Analyze Security Alert")

    st.write(
        "Enter security-log information and the AI/ML system "
        "will detect the possible security threat."
    )

    st.divider()

    with st.form("security_alert_form"):

        st.subheader("Security Log Information")

        source_ip = st.text_input(
            "Source IP Address",
            value="192.168.1.10"
        )

        failed_logins = st.number_input(
            "Failed Logins",
            min_value=0,
            value=20,
            step=1
        )

        request_count = st.number_input(
            "Request Count",
            min_value=0,
            value=100,
            step=1
        )

        suspicious_score = st.slider(
            "Suspicious Score",
            min_value=0.0,
            max_value=1.0,
            value=0.80,
            step=0.05
        )

        port = st.number_input(
            "Port",
            min_value=1,
            max_value=65535,
            value=22,
            step=1
        )

        analyze_button = st.form_submit_button(
            "🔎 Analyze Alert"
        )

    # --------------------------------
    # Analyze Security Alert
    # --------------------------------

    if analyze_button:

        log = {
            "failed_logins": failed_logins,
            "request_count": request_count,
            "suspicious_score": suspicious_score,
            "port": port
        }

        # AI/ML threat detection
        threat, severity, confidence = detect_incident(log)

        # Generate response recommendations
        recommendations = recommendations_text(threat)

        # AI-assisted explanation
        description = analyze_incident(
            threat,
            severity,
            source_ip,
            log
        )

        # --------------------------------
        # Automatically Create Incident
        # --------------------------------

        incident_id = create_incident(
            source_ip=source_ip,
            threat_type=threat,
            severity=severity,
            confidence=confidence,
            description=description,
            recommendation=recommendations
        )

        # --------------------------------
        # Display Result
        # --------------------------------

        st.success(
            f"✅ Security incident INC-{incident_id:04d} created successfully."
        )

        st.divider()

        st.subheader("🤖 AI/ML Analysis Result")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Threat",
                threat
            )

        with col2:
            st.metric(
                "Severity",
                severity
            )

        with col3:
            st.metric(
                "Confidence",
                f"{confidence:.1%}"
            )

        st.divider()

        st.subheader("🧠 Incident Analysis")

        st.write(description)

        st.subheader("🛡️ Recommended Response")

        st.code(
            recommendations,
            language="text"
        )

        st.info(
            "The system provides response recommendations for "
            "a security analyst. It does not automatically execute "
            "security actions."
        )