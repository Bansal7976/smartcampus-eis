from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import EnergyReading
from schemas import EnergyReadingCreate, EnergyReadingOut
from datetime import datetime

router = APIRouter(prefix="/readings", tags=["readings"])


@router.get("", response_model=list[EnergyReadingOut])
async def list_readings(
    limit: int = Query(default=90, le=500),
    offset: int = Query(default=0),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(EnergyReading).order_by(EnergyReading.timestamp.asc()).offset(offset).limit(limit))
    return result.scalars().all()


@router.post("", response_model=EnergyReadingOut)
async def create_reading(payload: EnergyReadingCreate, db: AsyncSession = Depends(get_db)):
    reading = EnergyReading(**payload.model_dump(), timestamp=datetime.utcnow())
    db.add(reading)
    await db.commit()
    await db.refresh(reading)
    return reading
