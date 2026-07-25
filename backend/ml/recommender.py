"""
Rule-based Decision Tree recommender.
"""
RULES = {
    "Empty-Classroom": {
        "priority": "P5",
        "action": "Auto-shutoff AC and lights immediately. Room has been empty for >15 min with full HVAC running. Relay triggered. Estimated saving: {saving:.0f} kWh this session.",
        "channel": "WhatsApp",
    },
    "Generator-Overrun": {
        "priority": "P4",
        "action": "Generator running {hours:.1f} hours — exceeds 12-hour threshold. Alert facilities team. Prepare solar backup or load reduction. Estimated CO₂ output today: {co2:.1f} kg.",
        "channel": "WhatsApp",
    },
    "Library-Spike": {
        "priority": "P3",
        "action": "Library energy at {kwh:.1f} kWh — above seasonal average. Activate daylight-responsive dimming. Check cooling setpoints. Cross-reference occupancy count.",
        "channel": "Dashboard",
    },
    "Unknown-Anomaly": {
        "priority": "P2",
        "action": "Unclassified anomaly detected with score {score:.3f}. Logging for manual review. Monitor next 30 minutes.",
        "channel": "Dashboard",
    },
}


def recommend(root_cause: str, reading: dict, confidence_score: float) -> dict:
    rule = RULES.get(root_cause, RULES["Unknown-Anomaly"])
    action = rule["action"].format(
        saving=reading.get("classroom_waste_kwh", 0),
        hours=reading.get("generator_run_hours", 0),
        co2=reading.get("generator_co2_kg", 0),
        kwh=reading.get("library_energy_kwh", 0),
        score=confidence_score,
    )
    return {
        "priority": rule["priority"],
        "recommended_action": action,
        "alert_channel": rule["channel"],
    }
