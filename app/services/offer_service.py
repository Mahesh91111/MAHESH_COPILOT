"""
=========================================================
Offer Service
AI HR Copilot
=========================================================
"""

from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.offer import Offer
from app.models.resume import Resume
from app.models.job import Job

from app.services.groq_service import GroqService
from app.prompts.offer_prompt import OFFER_PROMPT


class OfferService:

    @staticmethod
    def generate_offer_letter(
        resume_id: int,
        job_id: int,
        joining_date,
        company_name: str,
        hr_name: str,
        db: Session
    ):
        """
        Generate Offer Letter using Groq LLM
        """

        resume = (
            db.query(Resume)
            .filter(Resume.id == resume_id)
            .first()
        )

        if not resume:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Resume not found."
            )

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

        prompt = OFFER_PROMPT.template.format(
            candidate_name=resume.candidate_name,
            designation=job.job_title,
            department=job.department,
            location=job.location,
            employment_type=job.employment_type,
            salary=job.salary,
            joining_date=joining_date,
            company_name=company_name,
            hr_name=hr_name
        )

        offer_text = GroqService.generate(prompt)

        offer = Offer(
            resume_id=resume.id,
            job_id=job.id,
            candidate_name=resume.candidate_name,
            email=resume.email,
            phone=resume.phone,
            designation=job.job_title,
            department=job.department,
            location=job.location,
            employment_type=job.employment_type,
            salary=job.salary,
            joining_date=joining_date,
            offer_letter=offer_text,
            offer_status="GENERATED"
        )

        db.add(offer)
        db.commit()
        db.refresh(offer)

        return offer

    @staticmethod
    def get_offer_by_id(
        offer_id: int,
        db: Session
    ):

        offer = (
            db.query(Offer)
            .filter(Offer.id == offer_id)
            .first()
        )

        if not offer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Offer not found."
            )

        return offer

    @staticmethod
    def get_all_offers(
        db: Session
    ):

        return (
            db.query(Offer)
            .order_by(Offer.created_at.desc())
            .all()
        )

    @staticmethod
    def update_offer_status(
        offer_id: int,
        status_value: str,
        db: Session
    ):

        offer = (
            db.query(Offer)
            .filter(Offer.id == offer_id)
            .first()
        )

        if not offer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Offer not found."
            )

        offer.offer_status = status_value

        db.commit()
        db.refresh(offer)

        return offer

    @staticmethod
    def delete_offer(
        offer_id: int,
        db: Session
    ):

        offer = (
            db.query(Offer)
            .filter(Offer.id == offer_id)
            .first()
        )

        if not offer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Offer not found."
            )

        db.delete(offer)
        db.commit()

        return {
            "message": "Offer deleted successfully."
        }

    @staticmethod
    def search_offer_by_candidate(
        candidate_name: str,
        db: Session
    ):

        return (
            db.query(Offer)
            .filter(
                Offer.candidate_name.ilike(
                    f"%{candidate_name}%"
                )
            )
            .all()
        )

    @staticmethod
    def get_offers_by_status(
        status_value: str,
        db: Session
    ):

        return (
            db.query(Offer)
            .filter(
                Offer.offer_status == status_value
            )
            .all()
        )