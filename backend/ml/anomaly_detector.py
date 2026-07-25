"""
Isolation Forest anomaly detector.
"""
import os
import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "isolation_forest.pkl")
FEATURES = ["classroom_waste_kwh", "generator_run_hours", "library_energy_kwh"]


def train(df: pd.DataFrame) -> IsolationForest:
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    X = df[FEATURES].values
    model = IsolationForest(contamination=0.05, random_state=42, n_estimators=200)
    model.fit(X)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    print(f"[IF] Model trained on {len(X)} samples → {MODEL_PATH}")
    return model


def load() -> IsolationForest:
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


def model_exists() -> bool:
    return os.path.exists(MODEL_PATH)


def detect(reading: dict) -> dict:
    model = load()
    X = np.array([[reading["classroom_waste_kwh"], reading["generator_run_hours"], reading["library_energy_kwh"]]])
    score = float(model.score_samples(X)[0])
    anomaly_flag = int(model.predict(X)[0] == -1)

    if score < -0.15:
        severity = "HIGH"
    elif score < -0.05:
        severity = "MEDIUM"
    else:
        severity = "LOW"
        anomaly_flag = 0

    root_cause = "Normal"
    if anomaly_flag:
        if reading["classroom_waste_kwh"] > 50:
            root_cause = "Empty-Classroom"
        elif reading["generator_run_hours"] > 12:
            root_cause = "Generator-Overrun"
        elif reading["library_energy_kwh"] > 85:
            root_cause = "Library-Spike"
        else:
            root_cause = "Unknown-Anomaly"

    return {
        "anomaly_flag": anomaly_flag,
        "severity": severity,
        "confidence_score": round(abs(score), 4),
        "root_cause": root_cause,
    }
