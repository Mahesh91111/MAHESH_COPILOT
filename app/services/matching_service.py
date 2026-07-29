import json
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.resume import Resume
from app.models.job import Job

from app.services.groq_service import GroqService
from app.prompts.jd_match_prompt import (
    JD_MATCH_PROMPT,
    SKILL_GAP_PROMPT,
    RESUME_SCORE_PROMPT,
    RECOMMENDATION_PROMPT
)


def _parse_llm_response(response: str) -> dict:
    """
    Safely parse LLM response to JSON.
    Strips markdown code fences if present.
    """
    if not response or not response.strip():
        raise HTTPException(
            status_code=500,
            detail="LLM returned an empty response."
        )

    cleaned = response.strip()

    # Strip markdown code fences e.g. ```json ... ```
    if cleaned.startswith("```"):
        cleaned = cleaned.split("```")[1]
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
        cleaned = cleaned.strip()

    # Extract JSON object if extra text exists before/after
    start = cleaned.find("{")
    end   = cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        cleaned = cleaned[start:end+1]

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail=f"Invalid JSON returned by LLM: {cleaned[:300]}"
        )


def _build_resume_text(resume) -> str:
    return f"""
Candidate Name : {resume.candidate_name or "N/A"}

Skills :
{resume.skills or "N/A"}

Experience :
{resume.total_experience or "N/A"}

Education :
{resume.education or "N/A"}

Summary :
{resume.ai_summary or "N/A"}
"""


def _build_jd_text(job) -> str:
    return f"""
Job Title : {job.job_title or "N/A"}

Department : {job.department or "N/A"}

Experience : {job.experience or "N/A"}

Required Skills :
{job.required_skills or "N/A"}

Responsibilities :
{job.responsibilities or "N/A"}

Qualifications :
{job.qualifications or "N/A"}

Description :
{job.description or "N/A"}
"""


class MatchingService:

    @staticmethod
    def match_resume_with_job(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        if not resume:
            raise HTTPException(status_code=404, detail="Resume not found.")

        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found.")

        prompt = (
            JD_MATCH_PROMPT.template
            .replace("{resume}", _build_resume_text(resume))
            .replace("{job_description}", _build_jd_text(job))
        )

        response = GroqService.generate(prompt)
        return _parse_llm_response(response)

    @staticmethod
    def skill_gap_analysis(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        job = db.query(Job).filter(Job.id == job_id).first()

        if not resume or not job:
            raise HTTPException(status_code=404, detail="Resume or Job not found.")

        prompt = (
            SKILL_GAP_PROMPT.template
            .replace("{resume}", _build_resume_text(resume))
            .replace("{job_description}", _build_jd_text(job))
        )

        response = GroqService.generate(prompt)
        return _parse_llm_response(response)

    @staticmethod
    def resume_score(
        resume_id: int,
        db: Session
    ):
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        if not resume:
            raise HTTPException(status_code=404, detail="Resume not found.")

        prompt = RESUME_SCORE_PROMPT.template.replace("{resume}", _build_resume_text(resume))

        response = GroqService.generate(prompt)
        return _parse_llm_response(response)

    @staticmethod
    def recommendation(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        job = db.query(Job).filter(Job.id == job_id).first()

        if not resume or not job:
            raise HTTPException(status_code=404, detail="Resume or Job not found.")

        prompt = (
            RECOMMENDATION_PROMPT.template
            .replace("{resume}", _build_resume_text(resume))
            .replace("{job_description}", _build_jd_text(job))
        )

        response = GroqService.generate(prompt)
        return _parse_llm_response(response)
