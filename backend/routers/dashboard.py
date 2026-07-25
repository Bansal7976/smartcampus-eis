from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from database import get_db
from models import EnergyReading, Anomaly, Alert
from datetime import date

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary")
async def get_summary(db: AsyncSession = Depends(get_db)):
    total_kwh_waste = await db.scalar(select(func.sum(EnergyReading.classroom_waste_kwh))) or 0
    total_co2 = await db.scalar(select(func.sum(EnergyReading.generator_co2_kg))) or 0
    anomaly_count = await db.scalar(select(func.count(Anomaly.id)).where(Anomaly.anomaly_flag == 1)) or 0
    active_alerts = await db.scalar(select(func.count(Alert.id)).where(Alert.status == "pending")) or 0
    avg_waste = await db.scalar(select(func.avg(EnergyReading.classroom_waste_kwh))) or 0

    result = await db.execute(select(EnergyReading.timestamp, EnergyReading.classroom_waste_kwh).order_by(EnergyReading.timestamp.asc()))
    heatmap = [{"date": str(r.timestamp.date()), "value": r.classroom_waste_kwh} for r in result.all()]

    trend_result = await db.execute(select(EnergyReading.timestamp, EnergyReading.classroom_waste_kwh, EnergyReading.rolling_avg_7d).order_by(EnergyReading.timestamp.desc()).limit(30))
    trend = [{"date": str(r.timestamp.date()), "actual": r.classroom_waste_kwh, "rolling": r.rolling_avg_7d} for r in reversed(trend_result.all())]

    return {
        "total_kwh_saved": round(6000 - total_kwh_waste * 0.17, 1),
        "total_co2_kg": round(total_co2, 1),
        "anomaly_count": anomaly_count,
        "active_alerts": active_alerts,
        "avg_classroom_waste": round(avg_waste, 2),
        "heatmap": heatmap,
        "trend": trend,
    }
