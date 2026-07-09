from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.run import RunCreate, RunResponse, WeeklySummary
from app.services import run_service
from app.services.personal_record_service import check_personal_records, get_all_personal_records

router = APIRouter(prefix="/runs", tags=["runs"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_run(run_data: RunCreate, db: Session = Depends(get_db)):
    # Create the run through the existing service
    run_response = run_service.create_run(db, run_data)
    # Retrieve the ORM model to pass to PR detection
    from app.repositories.run_repository import get_run_by_id
    run_model = get_run_by_id(db, run_response.id)
    # Check if this run sets any personal records
    new_records = check_personal_records(db, run_model)
    return {**run_response.model_dump(), "new_records": new_records}


@router.get("", response_model=list[RunResponse])
def list_runs(db: Session = Depends(get_db)):
    return run_service.list_runs(db)


@router.get("/weekly-summary", response_model=WeeklySummary)
def get_weekly_summary(db: Session = Depends(get_db)):
    return run_service.get_weekly_summary(db)


@router.get("/personal-records")
def get_personal_records(db: Session = Depends(get_db)):
    return get_all_personal_records(db)


@router.get("/{run_id}", response_model=RunResponse)
def get_run(run_id: int, db: Session = Depends(get_db)):
    return run_service.get_run(db, run_id)


@router.delete("/{run_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_run(run_id: int, db: Session = Depends(get_db)):
    run_service.delete_run(db, run_id)