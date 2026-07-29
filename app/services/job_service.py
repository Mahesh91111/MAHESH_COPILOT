from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.job import Job
from app.schemas.job_schema import JobCreate, JobUpdate


class JobService:

    @staticmethod
    def create_job(db: Session, job: JobCreate):

        # Check duplicate job title
        existing_job = (
            db.query(Job)
            .filter(Job.job_title == job.job_title)
            .first()
        )

        if existing_job:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Job already exists."
            )

        new_job = Job(
            job_title=job.job_title,
            department=job.department,
            location=job.location,
            employment_type=job.employment_type,
            experience=job.experience,
            salary=job.salary,
            required_skills=job.required_skills,
            responsibilities=job.responsibilities,
            qualifications=job.qualifications,
            description=job.description
        )

        db.add(new_job)
        db.commit()
        db.refresh(new_job)

        return new_job

    @staticmethod
    def get_all_jobs(db: Session):

        jobs = (
            db.query(Job)
            .order_by(Job.created_at.desc())
            .all()
        )

        return jobs

    @staticmethod
    def get_job_by_id(job_id: int, db: Session):

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        if not job:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Job not found."
            )

        return job

    @staticmethod
    def update_job(
        job_id: int,
        job_data: JobUpdate,
        db: Session
    ):

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        if not job:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Job not found."
            )

        update_data = job_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(job, key, value)

        db.commit()
        db.refresh(job)

        return job

    @staticmethod
    def delete_job(job_id: int, db: Session):

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        if not job:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Job not found."
            )

        db.delete(job)
        db.commit()

        return {
            "message": "Job deleted successfully."
        }

    @staticmethod
    def search_jobs(
        keyword: str,
        db: Session
    ):

        jobs = (
            db.query(Job)
            .filter(
                Job.job_title.ilike(f"%{keyword}%")
            )
            .all()
        )

        return jobs

    @staticmethod
    def get_jobs_by_department(
        department: str,
        db: Session
    ):

        jobs = (
            db.query(Job)
            .filter(Job.department == department)
            .all()
        )

        return jobs

    @staticmethod
    def get_open_jobs(db: Session):

        jobs = (
            db.query(Job)
            .filter(Job.status == "OPEN")
            .all()
        )

        return jobs

    @staticmethod
    def close_job(
        job_id: int,
        db: Session
    ):

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        if not job:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Job not found."
            )

        job.status = "CLOSED"

        db.commit()
        db.refresh(job)

        return job