# AI Hypertension Monitoring System

Streamlit app that predicts hypertension risk, visualizes probability and health score, gives tailored lifestyle advice, and generates a PDF report. Built on a logistic regression model trained with BRFSS indicators.

## Features
- Auto BMI from height/weight; inclusive gender input.
- Risk prediction with animated probability and score bars.
- Personalized lifestyle advice (BMI, smoking, alcohol, activity, produce intake, age).
- PDF report generation and local patient logging (SQLite).

## Project Structure
- `app.py` — Streamlit UI, age grouping, risk display, recommendations, report download.
- `predict.py` — model load, `predict_risk`, `risk_description`.
- `recommendation.py` — `lifestyle_advice`.
- `database.py` — SQLite persistence.
- `report_generator.py` — PDF generation.
- `train_model.py` — retrain logistic regression and save `model/bp_model.pkl`.
- `requirements.txt`, `Procfile` — deployment support.

## Local Setup
```bash
python -m venv .venv
.venv\\Scripts\\activate           # Windows
pip install -r requirements.txt
streamlit run app.py
```
App runs at http://localhost:8501

## Deploy (Streamlit Community Cloud)
1) Push this repo to GitHub (branch `main`).  
2) Go to https://share.streamlit.io → New app.  
3) Repo: `Jenison717/Health_Monitor`, branch: `main`, app path: `app.py`.  
4) Deploy. Streamlit installs `requirements.txt` and runs the app.

## Deploy (Render Web Service)
- Build: `pip install -r requirements.txt`  
- Start: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`  
- Instance: free/starter; connect GitHub for auto-deploys.

## Notes
- `patients.db` and generated PDFs are ignored by git.  
- For production, add auth, HTTPS, encryption at rest, and audit logging.  
- If you change model features, retrain with `train_model.py` and update the UI accordingly.
