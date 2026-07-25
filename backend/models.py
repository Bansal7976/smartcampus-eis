"""
Three tables:
  EnergyReading  — raw sensor data
  Anomaly        — ML detection results linked to a reading
  Alert          — actionable notification for facilities staff
"""
from datetime import datetime
from sqlalchemy import String, Float, Boolean, Integer, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class EnergyReading(Base):
    __tablename__ = "energy_readings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    room_id: Mapped[str] = mapped_column(String(50))
    day_type: Mapped[str] = mapped_column(String(10))
    empty_classrooms_ac: Mapped[int] = mapped_column(Integer, default=0)
    corridor_fixtures_on: Mapped[int] = mapped_column(Integer, default=0)
    library_energy_kwh: Mapped[float] = mapped_column(Float, default=0.0)
    generator_run_hours: Mapped[float] = mapped_column(Float, default=0.0)
    classroom_waste_kwh: Mapped[float] = mapped_column(Float, default=0.0)
    corridor_waste_kwh: Mapped[float] = mapped_column(Float, default=0.0)
    generator_co2_kg: Mapped[float] = mapped_column(Float, default=0.0)
    rolling_avg_7d: Mapped[float] = mapped_column(Float, default=0.0)
    is_occupied: Mapped[bool] = mapped_column(Boolean, default=True)

    anomaly: Mapped["Anomaly"] = relationship("Anomaly", back_populates="reading", uselist=False)


class Anomaly(Base):
    __tablename__ = "anomalies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    reading_id: Mapped[int] = mapped_column(ForeignKey("energy_readings.id"))
    anomaly_flag: Mapped[int] = mapped_column(Integer, default=0)
    severity: Mapped[str] = mapped_column(String(10), default="LOW")
    confidence_score: Mapped[float] = mapped_column(Float, default=0.0)
    root_cause: Mapped[str] = mapped_column(String(100), default="")
    recommended_action: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    reading: Mapped["EnergyReading"] = relationship("EnergyReading", back_populates="anomaly")
    alert: Mapped["Alert"] = relationship("Alert", back_populates="anomaly", uselist=False)


class Alert(Base):
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    anomaly_id: Mapped[int] = mapped_column(ForeignKey("anomalies.id"))
    message: Mapped[str] = mapped_column(Text)
    channel: Mapped[str] = mapped_column(String(20), default="Dashboard")
    status: Mapped[str] = mapped_column(String(20), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    anomaly: Mapped["Anomaly"] = relationship("Anomaly", back_populates="alert")
