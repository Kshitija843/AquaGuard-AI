from datetime import datetime, timezone
from pathlib import Path
import json
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from .model import predict

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "reports.jsonl"
app = FastAPI(title="AquaGuard AI", description="Educational water-quality risk screening prototype")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

class Sample(BaseModel):
    location: str = Field(min_length=2, max_length=100)
    ph: float = Field(ge=0, le=14)
    turbidity: float = Field(ge=0, le=1000)
    tds: float = Field(ge=0, le=10000)
    chlorine: float = Field(ge=0, le=20)
    temperature: float = Field(ge=-5, le=100)
    coliform: float = Field(ge=0, le=100000)

class Issue(BaseModel):
    location: str = Field(min_length=2, max_length=100)
    category: str
    description: str = Field(min_length=8, max_length=1000)
    contact: str = Field(default="", max_length=100)

@app.get("/")
def home():
    return FileResponse(ROOT / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "AquaGuard AI", "model": "RandomForestClassifier", "training_data": "synthetic educational data"}

@app.post("/api/predict")
def make_prediction(sample: Sample):
    values = sample.model_dump(exclude={"location"})
    result = predict(values)
    record = {"type": "sample", "location": sample.location, **values, **result, "created_at": datetime.now(timezone.utc).isoformat()}
    DATA.parent.mkdir(parents=True, exist_ok=True)
    with DATA.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    return result

@app.post("/api/report")
def report_issue(issue: Issue):
    record = {"type": "issue", **issue.model_dump(), "created_at": datetime.now(timezone.utc).isoformat()}
    DATA.parent.mkdir(parents=True, exist_ok=True)
    with DATA.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    return {"message": "Report saved successfully. This demo stores reports locally; it does not notify authorities.", "id": datetime.now(timezone.utc).strftime("AG-%Y%m%d%H%M%S")}

@app.get("/api/summary")
def summary():
    records = []
    if DATA.exists():
        for line in DATA.read_text(encoding="utf-8").splitlines():
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    samples = [r for r in records if r.get("type") == "sample"]
    issues = [r for r in records if r.get("type") == "issue"]
    return {"total_samples": len(samples), "high_risk": sum(r.get("risk") == "High" for r in samples), "reports": len(issues), "recent": records[-5:][::-1]}
