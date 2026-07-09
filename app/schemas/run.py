from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class RunCreate(BaseModel):
    distance_km: float = Field(gt=0, description="Distance in kilometers")
    duration_minutes: float = Field(gt=0, description="Duration in minutes")
    date: date
    notes: str | None = None


class RunResponse(BaseModel):
    id: int
    distance_km: float
    duration_minutes: float
    date: date
    notes: str | None
    created_at: datetime
    pace_min_per_km: float

    model_config = ConfigDict(from_attributes=True)


class WeeklySummary(BaseModel):
    week_start: date
    week_end: date
    total_runs: int
    total_distance_km: float
    total_duration_minutes: float
    average_pace_min_per_km: float | None