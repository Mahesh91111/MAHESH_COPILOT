from typing import Any, Dict
from pydantic import BaseModel


class InterviewRequest(BaseModel):
    resume: Dict[str, Any]
    job_description: str


class FollowUpRequest(BaseModel):
    question: str


class AnswerEvaluationRequest(BaseModel):
    question: str
    answer: str


class InterviewResponse(BaseModel):
    success: bool
    message: str
    data: Dict[str, Any]