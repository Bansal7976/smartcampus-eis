"""
APScheduler in-process background job.
"""
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy import select
from database import AsyncSessionLocal
from models import EnergyReading, Anomaly, Alert
from ml.anomaly_detector import detect
from ml.recommender import recommend

scheduler = AsyncIOScheduler()


async def run_detection_cycle():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(EnergyReading).order_by(EnergyReading.id.desc()).limit(1))
        latest = result.scalar_one_or_none()
        if not latest:
            return

        reading_dict = {
            "classroom_waste_kwh": latest.classroom_waste_kwh,
            "generator_run_hours": latest.generator_run_hours,
            "library_energy_kwh": latest.library_energy_kwh,
            "generator_co2_kg": latest.generator_co2_kg,
        }

        detection = detect(reading_dict)
        rec = recommend(detection["root_cause"], reading_dict, detection["confidence_score"])

        if detection["anomaly_flag"] == 1:
            anomaly = Anomaly(
                reading_id=latest.id,
                anomaly_flag=detection["anomaly_flag"],
                severity=detection["severity"],
                confidence_score=detection["confidence_score"],
                root_cause=detection["root_cause"],
                recommended_action=rec["recommended_action"],
            )
            db.add(anomaly)
            await db.flush()

            alert = Alert(
                anomaly_id=anomaly.id,
                message=f"[{detection['severity']}] {detection['root_cause']} detected. {rec['recommended_action'][:120]}...",
                channel=rec["alert_channel"],
                status="pending",
            )
            db.add(alert)
            await db.commit()
            print(f"[Scheduler] Anomaly detected: {detection['severity']} — {detection['root_cause']}")


def start_scheduler():
    scheduler.add_job(run_detection_cycle, "interval", minutes=5, id="detection_cycle")
    scheduler.start()
    print("[Scheduler] Detection cycle running every 5 minutes.")
