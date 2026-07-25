from pydantic import BaseModel
from datetime import datetime


class EnergyReadingCreate(BaseModel):
    room_id: str = "CAMPUS-MAIN"
    day_type: str = "Weekday"
    empty_classrooms_ac: int = 0
    corridor_fixtures_on: int = 12
    library_energy_kwh: float = 70.0
    generator_run_hours: float = 7.5
    classroom_waste_kwh: float = 28.0
    corridor_waste_kwh: float = 2.88
    generator_co2_kg: float = 20.25
    rolling_avg_7d: float = 28.0
    is_occupied: bool = True


class EnergyReadingOut(EnergyReadingCreate):
    id: int
    timestamp: datetime
    model_config = {"from_attributes": True}


class AnomalyOut(BaseModel):
    id: int
    reading_id: int
    anomaly_flag: int
    severity: str
    confidence_score: float
    root_cause: str
    recommended_action: str
    created_at: datetime
    room_id: str
    classroom_waste_kwh: float
    generator_run_hours: float
    model_config = {"from_attributes": True}


class AlertOut(BaseModel):
    id: int
    anomaly_id: int
    message: str
    channel: str
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}


class DetectRequest(BaseModel):
    classroom_waste_kwh: float = 28.0
    generator_run_hours: float = 7.5
    library_energy_kwh: float = 70.0
    generator_co2_kg: float = 20.25


class DetectResponse(BaseModel):
    anomaly_flag: int
    severity: str
    confidence_score: float
    root_cause: str
    priority: str
    recommended_action: str
    alert_channel: str
