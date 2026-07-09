from datetime import date, timedelta

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import run_repository
from app.schemas.run import RunCreate, RunResponse, WeeklySummary


def calculate_pace(duration_minutes: float, distance_km: float) -> float:
    # Pace = minutes per kilometer
    return round(duration_minutes / distance_km, 2)


def create_run(db: Session, run_data: RunCreate) -> RunResponse:
    # Delegate database work to the repository
    run = run_repository.create_run(
        db=db,
        distance_km=run_data.distance_km,
        duration_minutes=run_data.duration_minutes,
        run_date=run_data.date,
        notes=run_data.notes,
    )
    # Build the response with computed pace
    return RunResponse(
        id=run.id,
        distance_km=run.distance_km,
        duration_minutes=run.duration_minutes,
        date=run.date,
        notes=run.notes,
        created_at=run.created_at,
        pace_min_per_km=calculate_pace(run.duration_minutes, run.distance_km),
    )


def get_run(db: Session, run_id: int) -> RunResponse:
    run = run_repository.get_run_by_id(db, run_id)
    if run is None:
        # Return a 404 error if the run doesn't exist
        raise HTTPException(status_code=404, detail="Run not found")
    return RunResponse(
        id=run.id,
        distance_km=run.distance_km,
        duration_minutes=run.duration_minutes,
        date=run.date,
        notes=run.notes,
        created_at=run.created_at,
        pace_min_per_km=calculate_pace(run.duration_minutes, run.distance_km),
    )


def list_runs(db: Session) -> list[RunResponse]:
    runs = run_repository.get_all_runs(db)
    # Convert each ORM model to a response schema with pace
    return [
        RunResponse(
            id=r.id,
            distance_km=r.distance_km,
            duration_minutes=r.duration_minutes,
            date=r.date,
            notes=r.notes,
            created_at=r.created_at,
            pace_min_per_km=calculate_pace(r.duration_minutes, r.distance_km),
        )
        for r in runs
    ]


def delete_run(db: Session, run_id: int) -> None:
    deleted = run_repository.delete_run(db, run_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Run not found")


def get_weekly_summary(db: Session) -> WeeklySummary:
    # Calculate the start and end of the current week (Monday to Sunday)
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    # Fetch only runs within this week
    runs = run_repository.get_runs_by_date_range(db, week_start, week_end)

    # Aggregate totals
    total_distance = sum(r.distance_km for r in runs)
    total_duration = sum(r.duration_minutes for r in runs)
    average_pace = calculate_pace(total_duration, total_distance) if total_distance > 0 else None

    return WeeklySummary(
        week_start=week_start,
        week_end=week_end,
        total_runs=len(runs),
        total_distance_km=round(total_distance, 2),
        total_duration_minutes=round(total_duration, 2),
        average_pace_min_per_km=average_pace,
    )