"""
=========================================================
Candidate Ranking Service
AI HR Copilot
=========================================================
"""

from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.resume import Resume
from app.models.job import Job
from app.models.ranking import Ranking

from app.services.matching_service import MatchingService


class RankingService:

    @staticmethod
    def rank_candidates(
        job_id: int,
        db: Session
    ):
        """
        Compare every resume with one Job Description
        and rank candidates.
        """

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        if not job:
            raise HTTPException(
                status_code=404,
                detail="Job not found."
            )

        resumes = db.query(Resume).all()

        if not resumes:
            raise HTTPException(
                status_code=404,
                detail="No resumes found."
            )

        # Remove previous rankings
        db.query(Ranking).filter(
            Ranking.job_id == job_id
        ).delete()

        db.commit()

        ranking_results = []

        for resume in resumes:

            result = MatchingService.match_resume_with_job(
                resume.id,
                job_id,
                db
            )

            ranking_results.append(
                {
                    "resume": resume,
                    "result": result
                }
            )

        # Highest score first
        ranking_results.sort(
            key=lambda x: x["result"]["matching_score"],
            reverse=True
        )

        rank = 1

        for item in ranking_results:

            resume = item["resume"]
            result = item["result"]

            ranking = Ranking(

                resume_id=resume.id,

                job_id=job_id,

                candidate_name=resume.candidate_name,

                matching_score=result["matching_score"],

                matched_skills=", ".join(
                    result["matched_skills"]
                ),

                missing_skills=", ".join(
                    result["missing_skills"]
                ),

                strengths=", ".join(
                    result["strengths"]
                ),

                weaknesses=", ".join(
                    result["weaknesses"]
                ),

                recommendation=result["recommendation"],

                reason=result["reason"],

                rank=rank

            )

            db.add(ranking)

            rank += 1

        db.commit()

        return (
            db.query(Ranking)
            .filter(Ranking.job_id == job_id)
            .order_by(Ranking.rank)
            .all()
        )

    @staticmethod
    def get_rankings(
        job_id: int,
        db: Session
    ):

        rankings = (
            db.query(Ranking)
            .filter(Ranking.job_id == job_id)
            .order_by(Ranking.rank)
            .all()
        )

        return rankings

    @staticmethod
    def get_top_candidates(
        job_id: int,
        limit: int,
        db: Session
    ):

        rankings = (
            db.query(Ranking)
            .filter(Ranking.job_id == job_id)
            .order_by(Ranking.rank)
            .limit(limit)
            .all()
        )

        return rankings

    @staticmethod
    def get_candidate_rank(
        resume_id: int,
        job_id: int,
        db: Session
    ):

        ranking = (
            db.query(Ranking)
            .filter(
                Ranking.resume_id == resume_id,
                Ranking.job_id == job_id
            )
            .first()
        )

        if not ranking:
            raise HTTPException(
                status_code=404,
                detail="Ranking not found."
            )

        return ranking

    @staticmethod
    def delete_ranking(
        job_id: int,
        db: Session
    ):

        rankings = (
            db.query(Ranking)
            .filter(Ranking.job_id == job_id)
            .all()
        )

        if not rankings:
            raise HTTPException(
                status_code=404,
                detail="Ranking not found."
            )

        (
            db.query(Ranking)
            .filter(Ranking.job_id == job_id)
            .delete()
        )

        db.commit()

        return {
            "message": "Ranking deleted successfully."
        }