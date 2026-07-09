from datetime import date, timedelta

from app.repositories import run_repository
from app.services.run_service import calculate_pace, get_weekly_summary


def test_calculate_pace_normal():
    # 30 minutes / 5 km = 6.0 min/km
    pace = calculate_pace(duration_minutes=30.0, distance_km=5.0)
    assert pace == 6.0


def test_calculate_pace_fractional():
    # 25 minutes / 4 km = 6.25 min/km
    pace = calculate_pace(duration_minutes=25.0, distance_km=4.0)
    assert pace == 6.25


def test_weekly_summary_empty(db_session):
    # With no runs logged, summary should show zeros
    summary = get_weekly_summary(db_session)
    assert summary.total_runs == 0
    assert summary.total_distance_km == 0.0
    assert summary.average_pace_min_per_km is None


def test_weekly_summary_with_runs(db_session):
    # Insert two runs for today via the repository
    today = date.today()
    run_repository.create_run(db_session, distance_km=5.0, duration_minutes=30.0, run_date=today)
    run_repository.create_run(db_session, distance_km=10.0, duration_minutes=55.0, run_date=today)

    summary = get_weekly_summary(db_session)
    assert summary.total_runs == 2
    assert summary.total_distance_km == 15.0
    assert summary.total_duration_minutes == 85.0
    assert summary.average_pace_min_per_km == 5.67