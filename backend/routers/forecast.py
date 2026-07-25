from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import EnergyReading
from ml.forecaster import forecast
import pandas as pd

router = APIRouter(prefix="/forecast", tags=["forecast"])


@router.get("/energy")
async def energy_forecast(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(EnergyReading.timestamp, EnergyReading.classroom_waste_kwh).order_by(EnergyReading.timestamp.asc()))
    rows = result.all()
    df = pd.DataFrame([{"timestamp": r.timestamp, "classroom_waste_kwh": r.classroom_waste_kwh} for r in rows])
    preds = forecast(df, periods=14)
    return [
        {
            "date": str(p["ds"])[:10],
            "predicted": round(p["yhat"], 2),
            "lower": round(p["yhat_lower"], 2),
            "upper": round(p["yhat_upper"], 2),
        }
        for p in preds
    ]
