from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.run import Run


def create_run(db: Session, distance_km: float, duration_minutes: float, run_date: date, notes: str | None = None) -> Run:
    run = Run(
        distance_km=distance_km,
        duration_minutes=duration_minutes,
        date=run_date,
        notes=notes,
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    return run


def get_run_by_id(db: Session, run_id: int) -> Run | None:
    statement = select(Run).where(Run.id == run_id)
    return db.execute(statement).scalar_one_or_none()


def get_all_runs(db: Session) -> list[Run]:
    statement = select(Run).order_by(Run.date.desc())
    return list(db.execute(statement).scalars().all())


def get_runs_by_date_range(db: Session, start_date: date, end_date: date) -> list[Run]:
    statement = (
        select(Run)
        .where(Run.date >= start_date, Run.date <= end_date)
        .order_by(Run.date.desc())
    )
    return list(db.execute(statement).scalars().all())


def delete_run(db: Session, run_id: int) -> bool:
    run = get_run_by_id(db, run_id)
    if run is None:
        return False
    db.delete(run)
    db.commit()
    return True