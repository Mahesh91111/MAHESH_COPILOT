from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ResumeBase(BaseModel):
    candidate_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    total_experience: Optional[str] = None
    skills: Optional[str] = None
    education: Optional[str] = None
    resume_text: Optional[str] = None
    ai_summary: Optional[str] = None
    resume_score: Optional[int] = None
    file_name: Optional[str] = None


class ResumeCreate(ResumeBase):
    resume_text: str
    file_name: str


class ResumeUpdate(BaseModel):
    candidate_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    total_experience: Optional[str] = None
    skills: Optional[str] = None
    education: Optional[str] = None
    ai_summary: Optional[str] = None
    resume_score: Optional[int] = None


class ResumeResponse(ResumeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)