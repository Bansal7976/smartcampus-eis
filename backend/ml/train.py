"""
Orchestrator: seeds DB → loads data → trains Isolation Forest.
"""
import asyncio
import pandas as pd
from sqlalchemy import select
from database import AsyncSessionLocal
from models import EnergyReading
from ml.anomaly_detector import train as train_if, model_exists
from seed_data import seed


async def run_training():
    await seed()

    if model_exists():
        print("[Train] Model already exists — skipping training.")
        return

    async with AsyncSessionLocal() as db:
        result = await db.execute(select(EnergyReading))
        rows = result.scalars().all()

    df = pd.DataFrame([
        {
            "classroom_waste_kwh": r.classroom_waste_kwh,
            "generator_run_hours": r.generator_run_hours,
            "library_energy_kwh": r.library_energy_kwh,
        }
        for r in rows
    ])

    train_if(df)
    print("[Train] Isolation Forest trained successfully.")


if __name__ == "__main__":
    asyncio.run(run_training())
