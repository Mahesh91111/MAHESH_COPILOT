from sqlalchemy.orm import Session

from app.models.resume import Resume
from app.schemas.resume_schema import ResumeCreate


class ResumeService:

    @staticmethod
    def create_resume(
        db: Session,
        resume_data: ResumeCreate
    ) -> Resume:

        resume = Resume(
            candidate_name=resume_data.candidate_name,
            email=resume_data.email,
            phone=resume_data.phone,
            total_experience=resume_data.total_experience,
            skills=resume_data.skills,
            education=resume_data.education,
            resume_text=resume_data.resume_text,
            ai_summary=resume_data.ai_summary,
            resume_score=resume_data.resume_score,
            file_name=resume_data.file_name,
        )

        db.add(resume)
        db.commit()
        db.refresh(resume)

        return resume

    @staticmethod
    def get_resume(
        db: Session,
        resume_id: int
    ):
        return (
            db.query(Resume)
            .filter(Resume.id == resume_id)
            .first()
        )

    @staticmethod
    def get_all_resumes(
        db: Session
    ):
        return (
            db.query(Resume)
            .order_by(Resume.created_at.desc())
            .all()
        )

    @staticmethod
    def delete_resume(
        db: Session,
        resume_id: int
    ):

        resume = (
            db.query(Resume)
            .filter(Resume.id == resume_id)
            .first()
        )

        if resume:
            db.delete(resume)
            db.commit()

        return resume