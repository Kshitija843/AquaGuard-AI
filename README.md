# AquaGuard AI — SDG 6 Capstone Project

An educational AI-powered water-quality risk screening and community reporting prototype aligned with **UN Sustainable Development Goal 6: Clean Water and Sanitation**.

## Features
- Enter six sample readings: pH, turbidity, total dissolved solids (TDS), residual chlorine, temperature and a coliform indicator.
- Random Forest classifier trained on a generated synthetic educational dataset.
- Low/high screening output, model score, threshold flags and cautious next-step guidance.
- Community water-concern reporting form.
- Dashboard with sample and report totals.
- Responsive HTML/CSS/JavaScript interface.

> **Important limitation:** This is a classroom prototype, not a certified water-testing device. Training data are synthetic and thresholds are illustrative. The model cannot establish that water is safe or unsafe. Do not use it for drinking-water decisions; use an accredited laboratory and local public-health guidance. Reports are stored locally and are not sent to authorities.

## Deploy online (Render)

This repository includes a `render.yaml` deployment blueprint. To create a hosted demo, open the Render deployment page below, sign in to Render, connect your GitHub account if asked, and approve deployment of this repository:

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/Kshitija843/AquaGuard-AI)

After deployment, Render will provide the public application URL. The free service may take a little time to start after inactivity. This prototype writes reports to local storage; hosted free instances may not retain those records across restarts, so do not enter private or sensitive information.

## Run locally
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Open http://127.0.0.1:8000. API documentation: http://127.0.0.1:8000/docs.

## Project structure
```text
AquaGuard-AI/
├── app/                 # FastAPI backend and ML model
├── static/              # Responsive frontend
├── data/                # Sample CSV; runtime reports are local
├── docs/                # Complete project report
├── screenshots/         # Application proof-of-work screenshots
├── requirements.txt
├── run.py
└── README.md
```

## Technology stack
- Python, FastAPI and Pydantic — backend API and validation.
- scikit-learn RandomForestClassifier and NumPy — educational ML model.
- HTML5, CSS3 and JavaScript — frontend.
- JSON Lines and CSV — local demo data.

## API endpoints
- `GET /api/health` — service and model status.
- `GET /api/summary` — dashboard counts.
- `POST /api/predict` — screen a water sample.
- `POST /api/report` — save a community concern.

## Validation checklist
1. Start the server and open the homepage.
2. Check `GET /api/health`.
3. Submit a sample using the risk-check form.
4. Confirm the dashboard sample count increments.
5. Submit a community report and confirm the report count increments.
6. Inspect `/docs` for API schemas.

See `docs/PROJECT_REPORT.md` for the full capstone report.
