# api/jobs.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db

from app.schemas.job_schema import (
    JobCreate,
    JobUpdate,
    JobResponse,
    DeleteResponse
)

from app.services.job_service import JobService

router = APIRouter(
    prefix="/jobs",
    tags=["Job Management"]
)


# -----------------------------------------------------
# Create Job
# -----------------------------------------------------

@router.post(
    "/",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED
)
def create_job(
    job: JobCreate,
    db: Session = Depends(get_db)
):
    return JobService.create_job(db=db, job=job)


# -----------------------------------------------------
# Get All Jobs
# -----------------------------------------------------

@router.get(
    "/",
    response_model=List[JobResponse]
)
def get_all_jobs(
    db: Session = Depends(get_db)
):
    return JobService.get_all_jobs(db)


# -----------------------------------------------------
# Get Job By ID
# -----------------------------------------------------

@router.get(
    "/{job_id}",
    response_model=JobResponse
)
def get_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    return JobService.get_job_by_id(job_id, db)


# -----------------------------------------------------
# Update Job
# -----------------------------------------------------

@router.put(
    "/{job_id}",
    response_model=JobResponse
)
def update_job(
    job_id: int,
    job: JobUpdate,
    db: Session = Depends(get_db)
):
    return JobService.update_job(
        job_id=job_id,
        job_data=job,
        db=db
    )


# -----------------------------------------------------
# Delete Job
# -----------------------------------------------------

@router.delete(
    "/{job_id}",
    response_model=DeleteResponse
)
def delete_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    return JobService.delete_job(job_id, db)


# -----------------------------------------------------
# Search Jobs
# -----------------------------------------------------

@router.get(
    "/search/{keyword}",
    response_model=List[JobResponse]
)
def search_jobs(
    keyword: str,
    db: Session = Depends(get_db)
):
    return JobService.search_jobs(
        keyword=keyword,
        db=db
    )


# -----------------------------------------------------
# Jobs By Department
# -----------------------------------------------------

@router.get(
    "/department/{department}",
    response_model=List[JobResponse]
)
def jobs_by_department(
    department: str,
    db: Session = Depends(get_db)
):
    return JobService.get_jobs_by_department(
        department=department,
        db=db
    )


# -----------------------------------------------------
# Get Open Jobs
# -----------------------------------------------------

@router.get(
    "/status/open",
    response_model=List[JobResponse]
)
def get_open_jobs(
    db: Session = Depends(get_db)
):
    return JobService.get_open_jobs(db)


# -----------------------------------------------------
# Close Job
# -----------------------------------------------------

@router.patch(
    "/{job_id}/close",
    response_model=JobResponse
)
def close_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    return JobService.close_job(
        job_id=job_id,
        db=db
    )


# -----------------------------------------------------
# AI Generate Job Description
# -----------------------------------------------------

@router.post("/generate")
def generate_job_description(
    job: JobCreate
):
    """
    Generates a professional Job Description
    using LangChain + Groq.

    Requires JobService.generate_job_description()
    or a dedicated GroqService implementation.
    """

    if not hasattr(JobService, "generate_job_description"):
        raise HTTPException(
            status_code=501,
            detail="AI Job Description generation is not implemented yet."
        )

    return JobService.generate_job_description(job)