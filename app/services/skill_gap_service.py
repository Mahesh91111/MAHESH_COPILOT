"""
=========================================================
Skill Gap Service
AI HR Copilot
=========================================================
"""

import json

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.resume import Resume
from app.models.job import Job

from app.services.groq_service import GroqService
from app.prompts.skill_gap_prompt import SKILL_GAP_PROMPT


class SkillGapService:
    """
    Service for Resume vs Job Description Skill Gap Analysis
    """

    @staticmethod
    def generate_skill_gap(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        """
        Generate complete skill gap analysis.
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

        resume_text = f"""
Candidate Name:
{resume.candidate_name}

Skills:
{resume.skills}

Experience:
{resume.experience}

Education:
{resume.education}

Certifications:
{resume.certifications}

Summary:
{resume.summary}
"""

        job_description = f"""
Job Title:
{job.job_title}

Experience:
{job.experience}

Required Skills:
{job.required_skills}

Responsibilities:
{job.responsibilities}

Qualifications:
{job.qualifications}

Description:
{job.description}
"""

        prompt = SKILL_GAP_PROMPT.format(
            resume=resume_text,
            job_description=job_description
        )

        try:
            response = GroqService.generate(prompt)

            response = SkillGapService._clean_response(response)

            return json.loads(response)

        except json.JSONDecodeError:
            raise HTTPException(
                status_code=500,
                detail="Groq returned invalid JSON."
            )

        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=str(e)
            )

    @staticmethod
    def get_missing_skills(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        """
        Return only missing skills.
        """

        result = SkillGapService.generate_skill_gap(
            resume_id,
            job_id,
            db
        )

        return {
            "missing_skills": result.get(
                "missing_skills",
                []
            )
        }

    @staticmethod
    def get_strengths(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        """
        Return candidate strengths.
        """

        result = SkillGapService.generate_skill_gap(
            resume_id,
            job_id,
            db
        )

        return {
            "strengths": result.get(
                "strengths",
                []
            )
        }

    @staticmethod
    def get_weaknesses(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        """
        Return candidate weaknesses.
        """

        result = SkillGapService.generate_skill_gap(
            resume_id,
            job_id,
            db
        )

        return {
            "weaknesses": result.get(
                "weaknesses",
                []
            )
        }

    @staticmethod
    def recommend_courses(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        """
        Return recommended courses.
        """

        result = SkillGapService.generate_skill_gap(
            resume_id,
            job_id,
            db
        )

        return {
            "recommended_courses": result.get(
                "recommended_courses",
                []
            )
        }

    @staticmethod
    def learning_roadmap(
        resume_id: int,
        job_id: int,
        db: Session
    ):
        """
        Return learning roadmap.
        """

        result = SkillGapService.generate_skill_gap(
            resume_id,
            job_id,
            db
        )

        return {
            "learning_roadmap": result.get(
                "learning_roadmap",
                []
            )
        }

    @staticmethod
    def _clean_response(response: str) -> str:
        """
        Remove markdown code blocks from LLM response.
        """

        response = response.strip()

        if response.startswith("```json"):
            response = response.replace(
                "```json",
                ""
            )

        if response.startswith("```"):
            response = response.replace(
                "```",
                ""
            )

        if response.endswith("```"):
            response = response[:-3]

        return response.strip()