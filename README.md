# 🛡️ AI-Based Security Incident Response System

An AI/ML-assisted cybersecurity application that analyzes security-log activity, detects and classifies potential threats, predicts incident severity, and provides response recommendations.

> **Important:** This project is an educational/portfolio system. It provides recommendations and does not automatically execute security actions on real systems.

## What the project does

```text
Security Log
     ↓
Data Preprocessing
     ↓
Machine Learning
     ↓
Threat Classification
     ↓
Severity Prediction
     ↓
Incident Creation
     ↓
AI-Assisted Explanation
     ↓
Response Recommendation
     ↓
Security Dashboard / Report
```

## Main features

- Security alert analysis
- ML-based threat classification
- Incident severity prediction
- Brute Force, DDoS, Malware, Phishing, Port Scan and Unauthorized Access categories
- Incident management
- AI-assisted incident explanation
- Response recommendations
- Dashboard and reports
- SQLite database
- Docker support
- Automated model training from the included demo dataset

## Technologies

- Python
- Streamlit
- Pandas
- Scikit-learn
- Random Forest
- SQLite
- Joblib
- Docker
- Pytest

## Project structure

```text
AI-Based Security Incident Response System/
│
├── app.py
├── config.py
│
├── database/
│   ├── connection.py
│   ├── models.py
│   └── migrations/
│
├── services/
│   ├── auth_service.py
│   ├── ai_service.py
│   ├── incident_service.py
│   ├── threat_detection_service.py
│   ├── response_service.py
│   └── report_service.py
│
├── utils/
│   ├── preprocess.py
│   ├── classifier.py
│   ├── logger.py
│   └── helpers.py
│
├── pages/
│   ├── dashboard.py
│   ├── incidents.py
│   ├── alerts.py
│   ├── response.py
│   ├── reports.py
│   └── settings.py
│
├── models/
│   ├── threat_classifier.pkl
│   ├── severity_model.pkl
│   └── vectorizer.pkl
│
├── data/
│   ├── security_logs.csv
│   ├── incident_dataset.csv
│   └── threat_signatures.json
│
├── tests/
│   ├── test_detection.py
│   ├── test_incident.py
│   └── test_response.py
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Run locally

### 1. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the application

```bash
streamlit run app.py
```

Open the URL shown by Streamlit, normally:

```text
http://localhost:8501
```

### 4. Try the demo

Go to **Alerts** and enter:

```text
Source IP: 192.168.1.10
Failed Logins: 25
Request Count: 100
Suspicious Score: 0.80
Port: 22
```

The ML model should identify a suspicious login pattern and show a threat, severity and recommended response.

## Run tests

```bash
pytest
```

## Docker

```bash
docker compose up --build
```

Then open:

```text
http://localhost:8501
```

## How to explain this project in an interview

> I developed an AI-Based Security Incident Response System that analyzes security logs using machine learning. It detects and classifies potential cyber threats, predicts their severity, creates incidents, generates an AI-assisted explanation, and provides recommended response actions through a Streamlit dashboard. The system is designed to reduce the manual effort required to review large numbers of security alerts.

## Resume bullet

**AI-Based Security Incident Response System** — Built an AI/ML cybersecurity application using Python, Scikit-learn and Streamlit to analyze security logs, classify threats, predict incident severity, generate incident reports and provide response recommendations through an interactive dashboard.
