# api/interview.py

from fastapi import APIRouter, HTTPException, status

from app.schemas.interview_schema import (
    InterviewRequest,
    InterviewResponse,
    FollowUpRequest,
    AnswerEvaluationRequest,
)

from app.services.interview_service import interview_service

router = APIRouter(
    prefix="/interview",
    tags=["Interview Generator"]
)


# ==========================================================
# Generate Complete Interview Questions
# ==========================================================

@router.post(
    "/generate",
    response_model=InterviewResponse,
    status_code=status.HTTP_200_OK
)
def generate_interview_questions(request: InterviewRequest):
    """
    Generate Technical, HR, Coding and Scenario Questions.
    """

    try:
        result = interview_service.generate_questions(
            resume_data=request.resume,
            job_description=request.job_description
        )

        return InterviewResponse(
            success=True,
            message="Interview questions generated successfully.",
            data=result
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================================
# Technical Questions
# ==========================================================

@router.post("/technical")
def technical_questions(request: InterviewRequest):

    try:
        questions = interview_service.technical_questions(
            resume_data=request.resume,
            job_description=request.job_description
        )

        return {
            "success": True,
            "technical_questions": questions
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================================
# HR Questions
# ==========================================================

@router.post("/hr")
def hr_questions(request: InterviewRequest):

    try:
        questions = interview_service.hr_questions(
            resume_data=request.resume,
            job_description=request.job_description
        )

        return {
            "success": True,
            "hr_questions": questions
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================================
# Coding Questions
# ==========================================================

@router.post("/coding")
def coding_questions(request: InterviewRequest):

    try:
        questions = interview_service.coding_questions(
            resume_data=request.resume,
            job_description=request.job_description
        )

        return {
            "success": True,
            "coding_questions": questions
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================================
# Scenario Questions
# ==========================================================

@router.post("/scenario")
def scenario_questions(request: InterviewRequest):

    try:
        questions = interview_service.scenario_questions(
            resume_data=request.resume,
            job_description=request.job_description
        )

        return {
            "success": True,
            "scenario_questions": questions
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================================
# Follow-up Questions
# ==========================================================

@router.post("/followup")
def followup_questions(request: FollowUpRequest):

    try:
        questions = interview_service.followup_questions(
            question=request.question
        )

        return {
            "success": True,
            "follow_up_questions": questions
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================================
# Evaluate Candidate Answer
# ==========================================================

@router.post("/evaluate")
def evaluate_answer(request: AnswerEvaluationRequest):

    try:
        result = interview_service.evaluate_answer(
            question=request.question,
            answer=request.answer
        )

        return {
            "success": True,
            "evaluation": result
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )