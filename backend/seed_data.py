"""
Seeder: generates 90 days of synthetic campus energy data (Apr 1 – Jun 29 2026)
and inserts into the SQLite DB if the table is empty.
"""
import asyncio
import random
import numpy as np
import pandas as pd
from sqlalchemy import select
from database import AsyncSessionLocal, init_db
from models import EnergyReading

random.seed(42)
np.random.seed(42)


async def seed():
    await init_db()
    async with AsyncSessionLocal() as db:
        count = await db.scalar(select(EnergyReading).limit(1))
        if count is not None:
            return

        dates = pd.date_range("2026-04-01", periods=90, freq="D")
        records = []

        for i, date in enumerate(dates):
            is_weekend = date.weekday() >= 5
            day_type = "Weekend" if is_weekend else "Weekday"

            base_empty = 1 if is_weekend else 3
            empty = max(0, int(np.random.normal(base_empty, 1.2)))

            if date.date() == pd.Timestamp("2026-04-15").date():
                empty = 14

            if date.date() == pd.Timestamp("2026-05-01").date():
                gen_hours = 18.0
            else:
                gen_hours = round(max(0, np.random.normal(7.5 if not is_weekend else 4, 1.5)), 1)

            corridor = max(0, int(np.random.normal(14 if not is_weekend else 8, 2)))

            week_num = i // 7
            lib_base = 62 + (week_num / 13) * 43
            lib_kwh = round(max(20, np.random.normal(lib_base, 8)), 2)

            classroom_waste = round(empty * 3.5 * 4, 1)
            corridor_waste = round(corridor * 0.02 * 12, 2)
            co2 = round(gen_hours * 2.7, 1)

            records.append({
                "timestamp": date.to_pydatetime(),
                "room_id": "CAMPUS-MAIN",
                "day_type": day_type,
                "empty_classrooms_ac": empty,
                "corridor_fixtures_on": corridor,
                "library_energy_kwh": lib_kwh,
                "generator_run_hours": gen_hours,
                "classroom_waste_kwh": classroom_waste,
                "corridor_waste_kwh": corridor_waste,
                "generator_co2_kg": co2,
                "rolling_avg_7d": 0.0,
                "is_occupied": not is_weekend,
            })

        df = pd.DataFrame(records)
        df["rolling_avg_7d"] = df["classroom_waste_kwh"].rolling(7, min_periods=1).mean().round(2)

        for _, row in df.iterrows():
            db.add(EnergyReading(**row.to_dict()))

        await db.commit()
        print(f"[Seeder] Inserted {len(df)} energy readings.")


if __name__ == "__main__":
    asyncio.run(seed())
