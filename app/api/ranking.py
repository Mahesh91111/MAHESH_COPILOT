from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.matching_service import MatchingService
from app.services.ranking_service import RankingService

router = APIRouter(
    prefix="/ranking",
    tags=["Resume vs JD Matching"]
)


@router.post("/match/{resume_id}/{job_id}", status_code=status.HTTP_200_OK)
def match_resume(resume_id: int, job_id: int, db: Session = Depends(get_db)):
    """Compare Resume with Job Description"""
    return MatchingService.match_resume_with_job(resume_id=resume_id, job_id=job_id, db=db)


@router.get("/resume-score/{resume_id}", status_code=status.HTTP_200_OK)
def resume_score(resume_id: int, db: Session = Depends(get_db)):
    """Generate Resume Score"""
    return MatchingService.resume_score(resume_id=resume_id, db=db)


@router.post("/skill-gap/{resume_id}/{job_id}", status_code=status.HTTP_200_OK)
def skill_gap_analysis(resume_id: int, job_id: int, db: Session = Depends(get_db)):
    """Find Missing Skills"""
    return MatchingService.skill_gap_analysis(resume_id=resume_id, job_id=job_id, db=db)


@router.post("/recommendation/{resume_id}/{job_id}", status_code=status.HTTP_200_OK)
def recommendation(resume_id: int, job_id: int, db: Session = Depends(get_db)):
    """AI Hiring Recommendation"""
    return MatchingService.recommendation(resume_id=resume_id, job_id=job_id, db=db)


@router.post("/job/{job_id}/rank", status_code=status.HTTP_200_OK)
def rank_candidates(job_id: int, db: Session = Depends(get_db)):
    """Rank all candidates for a job"""
    return RankingService.rank_candidates(job_id=job_id, db=db)


@router.get("/job/{job_id}", status_code=status.HTTP_200_OK)
def get_rankings(job_id: int, db: Session = Depends(get_db)):
    """Get all rankings for a job"""
    return RankingService.get_rankings(job_id=job_id, db=db)


@router.get("/job/{job_id}/top", status_code=status.HTTP_200_OK)
def top_candidates(job_id: int, limit: int = 5, db: Session = Depends(get_db)):
    """Get top N candidates for a job"""
    return RankingService.get_top_candidates(job_id=job_id, limit=limit, db=db)


@router.get("/job/{job_id}/candidate/{resume_id}", status_code=status.HTTP_200_OK)
def candidate_rank(resume_id: int, job_id: int, db: Session = Depends(get_db)):
    """Get rank of a specific candidate for a job"""
    return RankingService.get_candidate_rank(resume_id=resume_id, job_id=job_id, db=db)


@router.delete("/job/{job_id}", status_code=status.HTTP_200_OK)
def delete_ranking(job_id: int, db: Session = Depends(get_db)):
    """Delete all rankings for a job"""
    return RankingService.delete_ranking(job_id=job_id, db=db)
