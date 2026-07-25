from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, extract
from database import get_db
from models import EnergyReading, Anomaly, Alert

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/esg")
async def esg_report(db: AsyncSession = Depends(get_db)):
    total_waste = await db.scalar(select(func.sum(EnergyReading.classroom_waste_kwh))) or 0
    total_co2 = await db.scalar(select(func.sum(EnergyReading.generator_co2_kg))) or 0
    avg_lib = await db.scalar(select(func.avg(EnergyReading.library_energy_kwh))) or 0
    total_days = await db.scalar(select(func.count(EnergyReading.id))) or 1
    confirmed = await db.scalar(select(func.count(Alert.id)).where(Alert.status == "confirmed")) or 0
    total_alert = await db.scalar(select(func.count(Alert.id))) or 1
    high_ct = await db.scalar(select(func.count(Anomaly.id)).where(Anomaly.severity == "HIGH")) or 0

    return {
        "environmental": {
            "classroom_waste_total_kwh": round(total_waste, 1),
            "classroom_waste_avg_kwh_day": round(total_waste / total_days, 2),
            "generator_co2_total_kg": round(total_co2, 1),
            "library_avg_kwh_day": round(avg_lib, 2),
            "target_reduction_pct": 83,
            "projected_annual_saving_kwh": 6000,
            "projected_annual_saving_inr": 48000,
        },
        "social": {
            "inspection_rounds_reduction_pct": 80,
            "thermal_comfort_target_pct": 85,
            "students_faculty_impacted": 5000,
            "air_quality_zones_monitored": 1,
        },
        "governance": {
            "alerts_total": total_alert,
            "alerts_confirmed": confirmed,
            "response_rate_pct": round(confirmed / total_alert * 100, 1) if total_alert else 0,
            "high_anomalies_detected": high_ct,
            "audit_trail_automated": True,
            "naac_ready": True,
            "roi_payback_months": 18,
        },
    }


@router.get("/weekly")
async def weekly_report(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(EnergyReading).order_by(EnergyReading.timestamp.desc()).limit(7))
    rows = result.scalars().all()
    total_waste = sum(r.classroom_waste_kwh for r in rows)
    total_co2 = sum(r.generator_co2_kg for r in rows)

    anomaly_result = await db.execute(select(func.count(Anomaly.id)).where(Anomaly.anomaly_flag == 1))
    anomaly_count = anomaly_result.scalar() or 0

    return {
        "period": "Last 7 days",
        "kwh_waste": round(total_waste, 1),
        "kwh_saved_est": round(total_waste * 0.17, 1),
        "co2_kg": round(total_co2, 1),
        "anomalies": anomaly_count,
        "top_zone": "Classroom Block A",
        "response_rate": "N/A — confirm alerts to track",
    }


@router.get("/monthly")
async def monthly_report(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(
            extract("month", EnergyReading.timestamp).label("month"),
            func.sum(EnergyReading.classroom_waste_kwh).label("total_waste"),
            func.avg(EnergyReading.library_energy_kwh).label("avg_library"),
            func.sum(EnergyReading.generator_co2_kg).label("total_co2"),
        ).group_by("month").order_by("month")
    )
    months = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return [
        {
            "month": months[int(r.month)],
            "waste_kwh": round(r.total_waste, 1),
            "avg_lib_kwh": round(r.avg_library, 1),
            "co2_kg": round(r.total_co2, 1),
        }
        for r in result.all()
    ]
