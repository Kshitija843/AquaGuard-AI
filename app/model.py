"""Educational water-risk screening model. Synthetic training data; not a certified test."""
import numpy as np
from sklearn.ensemble import RandomForestClassifier

FEATURES = ["ph", "turbidity", "tds", "chlorine", "temperature", "coliform"]

def _risk_label(ph, turbidity, tds, chlorine, temperature, coliform):
    # Illustrative thresholds for a classroom prototype, not regulatory limits.
    score = 0
    if ph < 6.5 or ph > 8.5: score += 2
    if turbidity > 5: score += 2
    if tds > 500: score += 1
    if chlorine < 0.2 or chlorine > 1.0: score += 1
    if temperature > 30: score += 1
    if coliform > 0: score += 3
    return int(score >= 3)

def train_model():
    rng = np.random.default_rng(42)
    n = 6000
    X = np.column_stack([
        rng.uniform(4.5, 10.0, n), rng.uniform(0, 20, n),
        rng.uniform(50, 1200, n), rng.uniform(0, 2, n),
        rng.uniform(5, 40, n), rng.choice([0, 1, 2, 5, 10, 20], n, p=[.50, .15, .12, .10, .08, .05])
    ])
    y = np.array([_risk_label(*row) for row in X])
    model = RandomForestClassifier(n_estimators=140, max_depth=10, random_state=42, class_weight="balanced")
    model.fit(X, y)
    return model

MODEL = train_model()

def predict(values):
    row = np.array([[float(values[k]) for k in FEATURES]])
    risk = int(MODEL.predict(row)[0])
    probability = float(MODEL.predict_proba(row)[0][1])
    v = {k: float(values[k]) for k in FEATURES}
    flags = []
    if not 6.5 <= v["ph"] <= 8.5: flags.append("pH is outside the illustrative 6.5–8.5 screening range.")
    if v["turbidity"] > 5: flags.append("Turbidity is elevated in this prototype's screening rules.")
    if v["tds"] > 500: flags.append("TDS is above the prototype's 500 mg/L reference value.")
    if not 0.2 <= v["chlorine"] <= 1.0: flags.append("Residual chlorine is outside the prototype's reference range.")
    if v["coliform"] > 0: flags.append("Coliform indicator is non-zero; arrange accredited microbiological testing.")
    if v["temperature"] > 30: flags.append("Water temperature is above 30°C; interpret alongside other measurements.")
    recommendation = ("Do not treat this prediction as proof of safety. Avoid drinking water with suspected contamination and contact the local water authority or an accredited laboratory for testing."
        if risk else "No major warning was detected by this prototype. This does not certify the water as safe; use an accredited laboratory for drinking-water decisions.")
    return {"risk": "High" if risk else "Low", "probability": round(probability * 100, 1), "flags": flags, "recommendation": recommendation}
