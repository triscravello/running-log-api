from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.personal_record import PersonalRecord
from app.models.run import Run


def check_personal_records(db: Session, run: Run) -> list[str]:
    new_records: list[str] = []
    pace = run.duration_minutes / run.distance_km

    # Each tuple: (category name, value to compare, whether lower is better)
    checks = [
        ("fastest_pace", pace, True),
        ("longest_distance", run.distance_km, False),
        ("longest_duration", run.duration_minutes, False),
    ]

    for category, value, lower_is_better in checks:
        statement = select(PersonalRecord).where(PersonalRecord.category == category)
        existing = db.execute(statement).scalar_one_or_none()

        is_new_record = False
        if existing is None:
            is_new_record = True
        elif lower_is_better and value < existing.value:
            is_new_record = True
        elif not lower_is_better and value > existing.value:
            is_new_record = True

        if is_new_record:
            if existing:
                # Update the existing record in place
                existing.value = value
                existing.run_id = run.id
            else:
                # Create a brand new record entry
                record = PersonalRecord(
                    category=category,
                    value=round(value, 2),
                    run_id=run.id,
                )
                db.add(record)

            label = category.replace("_", " ").title()
            new_records.append(f"{label}: {round(value, 2)}")

    db.commit()
    return new_records


def get_all_personal_records(db: Session) -> list[dict]:
    statement = select(PersonalRecord)
    records = db.execute(statement).scalars().all()
    return [
        {
            "category": r.category,
            "value": r.value,
            "run_id": r.run_id,
            "achieved_at": r.achieved_at,
        }
        for r in records
    ]