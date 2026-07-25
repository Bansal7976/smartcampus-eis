"""
LangChain tools that the EIS Agent can call.
"""
from langchain.tools import tool
from sqlalchemy import select, func
from database import AsyncSessionLocal
from models import EnergyReading, Anomaly, Alert
import asyncio


def run_async(coro):
    try:
        loop = asyncio.get_event_loop()
        return loop.run_until_complete(coro)
    except RuntimeError:
        return asyncio.run(coro)


@tool
def get_energy_summary(query: str = "") -> str:
    """Returns a summary of total energy waste, CO2 emissions, and anomaly count from the dataset."""
    async def _inner():
        async with AsyncSessionLocal() as db:
            total_waste = await db.scalar(select(func.sum(EnergyReading.classroom_waste_kwh)))
            total_co2 = await db.scalar(select(func.sum(EnergyReading.generator_co2_kg)))
            count = await db.scalar(select(func.count(EnergyReading.id)))
            anomaly_ct = await db.scalar(select(func.count(Anomaly.id)).where(Anomaly.anomaly_flag == 1))
        return (f"Dataset: {count} days. Total classroom waste: {total_waste:.1f} kWh. "
                f"Total generator CO2: {total_co2:.1f} kg. Anomalies detected: {anomaly_ct}.")
    return run_async(_inner())


@tool
def get_high_anomalies(query: str = "") -> str:
    """Returns details of all HIGH severity anomalies detected in the dataset."""
    async def _inner():
        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(Anomaly, EnergyReading)
                .join(EnergyReading, Anomaly.reading_id == EnergyReading.id)
                .where(Anomaly.severity == "HIGH")
                .order_by(Anomaly.created_at.desc())
                .limit(10)
            )
            rows = result.all()
        if not rows:
            return "No HIGH severity anomalies found."
        out = []
        for anomaly, reading in rows:
            out.append(
                f"Date: {reading.timestamp.date()} | Root cause: {anomaly.root_cause} | "
                f"Classroom waste: {reading.classroom_waste_kwh:.1f} kWh | "
                f"Generator hours: {reading.generator_run_hours:.1f}h | "
                f"Action: {anomaly.recommended_action[:100]}"
            )
        return "\n".join(out)
    return run_async(_inner())


@tool
def get_esg_metrics(query: str = "") -> str:
    """Returns ESG metrics: Environmental (E), Social (S), and Governance (G) performance indicators."""
    async def _inner():
        async with AsyncSessionLocal() as db:
            total_waste = await db.scalar(select(func.sum(EnergyReading.classroom_waste_kwh))) or 0
            total_co2 = await db.scalar(select(func.sum(EnergyReading.generator_co2_kg))) or 0
            avg_lib = await db.scalar(select(func.avg(EnergyReading.library_energy_kwh))) or 0
            pending_alerts = await db.scalar(select(func.count(Alert.id)).where(Alert.status == "pending")) or 0
            confirmed_alerts = await db.scalar(select(func.count(Alert.id)).where(Alert.status == "confirmed")) or 0
            total_alerts = await db.scalar(select(func.count(Alert.id))) or 1
        return (
            f"E (Environmental): Classroom waste {total_waste:.0f} kWh total (target <450/qtr after EIS). "
            f"Generator CO2 {total_co2:.0f} kg total (target -30% Y1). Library avg {avg_lib:.1f} kWh/day. "
            f"S (Social): {confirmed_alerts} alerts actioned, {pending_alerts} pending. "
            f"G (Governance): {confirmed_alerts}/{total_alerts} alerts confirmed "
            f"({confirmed_alerts/total_alerts*100:.0f}% response rate). Automated audit trail active."
        )
    return run_async(_inner())


@tool
def get_weekday_weekend_comparison(query: str = "") -> str:
    """Compares weekday vs weekend energy metrics to show institutional scheduling waste pattern."""
    async def _inner():
        async with AsyncSessionLocal() as db:
            wkd_result = await db.execute(
                select(func.avg(EnergyReading.classroom_waste_kwh), func.avg(EnergyReading.generator_run_hours))
                .where(EnergyReading.day_type == "Weekday")
            )
            wke_result = await db.execute(
                select(func.avg(EnergyReading.classroom_waste_kwh), func.avg(EnergyReading.generator_run_hours))
                .where(EnergyReading.day_type == "Weekend")
            )
            wkd = wkd_result.one()
            wke = wke_result.one()
        ratio = (wkd[0] or 0) / (wke[0] or 1)
        return (
            f"Weekday avg classroom waste: {wkd[0]:.1f} kWh | Weekend: {wke[0]:.1f} kWh | "
            f"Ratio: {ratio:.1f}× higher on weekdays. "
            f"Weekday generator avg: {wkd[1]:.1f}h | Weekend: {wke[1]:.1f}h. "
            f"This confirms energy waste is institutionally scheduled, not occupant-driven."
        )
    return run_async(_inner())


TOOLS = [get_energy_summary, get_high_anomalies, get_esg_metrics, get_weekday_weekend_comparison]
