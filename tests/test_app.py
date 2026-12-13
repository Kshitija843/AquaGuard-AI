from fastapi.testclient import TestClient
import app.main as main


def test_homepage_and_health():
    client = TestClient(main.app)
    assert client.get("/").status_code == 200
    health = client.get("/api/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"


def test_prediction_and_report_are_recorded(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DATA", tmp_path / "reports.jsonl")
    client = TestClient(main.app)

    prediction = client.post("/api/predict", json={
        "location": "College sample",
        "ph": 7.2,
        "turbidity": 2,
        "tds": 250,
        "chlorine": 0.5,
        "temperature": 24,
        "coliform": 0
    })
    assert prediction.status_code == 200
    assert prediction.json()["risk"] in {"Low", "High"}

    report = client.post("/api/report", json={
        "location": "College sample",
        "category": "Unusual colour",
        "description": "Water looks unusually cloudy today."
    })
    assert report.status_code == 200
    assert "saved successfully" in report.json()["message"]

    summary = client.get("/api/summary").json()
    assert summary["total_samples"] == 1
    assert summary["reports"] == 1


def test_invalid_ph_is_rejected():
    client = TestClient(main.app)
    response = client.post("/api/predict", json={
        "location": "Test",
        "ph": 18,
        "turbidity": 2,
        "tds": 250,
        "chlorine": 0.5,
        "temperature": 24,
        "coliform": 0
    })
    assert response.status_code == 422
