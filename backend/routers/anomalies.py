from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import EnergyReading, Anomaly, Alert
from schemas import AnomalyOut, DetectRequest, DetectResponse
from ml.anomaly_detector import detect
from ml.recommender import recommend

router = APIRouter(prefix="/anomalies", tags=["anomalies"])


@router.get("", response_model=list[AnomalyOut])
async def list_anomalies(
    severity: str | None = Query(default=None),
    limit: int = Query(default=20, le=100),
    db: AsyncSession = Depends(get_db),
):
    query = (
        select(Anomaly, EnergyReading)
        .join(EnergyReading, Anomaly.reading_id == EnergyReading.id)
        .where(Anomaly.anomaly_flag == 1)
        .order_by(Anomaly.created_at.desc())
        .limit(limit)
    )
    if severity:
        query = query.where(Anomaly.severity == severity.upper())
    result = await db.execute(query)
    return [
        AnomalyOut(
            id=anomaly.id,
            reading_id=anomaly.reading_id,
            anomaly_flag=anomaly.anomaly_flag,
            severity=anomaly.severity,
            confidence_score=anomaly.confidence_score,
            root_cause=anomaly.root_cause,
            recommended_action=anomaly.recommended_action,
            created_at=anomaly.created_at,
            room_id=reading.room_id,
            classroom_waste_kwh=reading.classroom_waste_kwh,
            generator_run_hours=reading.generator_run_hours,
        )
        for anomaly, reading in result.all()
    ]


@router.post("/detect", response_model=DetectResponse)
async def detect_anomaly(payload: DetectRequest, db: AsyncSession = Depends(get_db)):
    reading_dict = payload.model_dump()
    detection = detect(reading_dict)
    rec = recommend(detection["root_cause"], reading_dict, detection["confidence_score"])

    if detection["anomaly_flag"] == 1:
        result = await db.execute(select(EnergyReading).order_by(EnergyReading.id.desc()).limit(1))
        latest = result.scalar_one_or_none()
        reading_id = latest.id if latest else 1

        anomaly = Anomaly(
            reading_id=reading_id,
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
            message=f"[{detection['severity']}] {detection['root_cause']}: {rec['recommended_action'][:150]}",
            channel=rec["alert_channel"],
            status="pending",
        )
        db.add(alert)
        await db.commit()

    return DetectResponse(
        **detection,
        priority=rec["priority"],
        recommended_action=rec["recommended_action"],
        alert_channel=rec["alert_channel"],
    )
