from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


# -----------------------------
# Create Job Schema
# -----------------------------
class JobCreate(BaseModel):
    job_title: str = Field(..., max_length=200)
    department: str = Field(..., max_length=100)
    location: Optional[str] = None
    employment_type: str = "Full-Time"
    experience: str
    salary: Optional[str] = None
    required_skills: str
    responsibilities: Optional[str] = None
    qualifications: Optional[str] = None
    description: str


# -----------------------------
# Update Job Schema
# -----------------------------
class JobUpdate(BaseModel):
    job_title: Optional[str] = None
    department: Optional[str] = None
    location: Optional[str] = None
    employment_type: Optional[str] = None
    experience: Optional[str] = None
    salary: Optional[str] = None
    required_skills: Optional[str] = None
    responsibilities: Optional[str] = None
    qualifications: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None


# -----------------------------
# Job Response Schema
# -----------------------------
class JobResponse(BaseModel):
    id: int
    job_title: str
    department: str
    location: Optional[str]
    employment_type: str
    experience: str
    salary: Optional[str]
    required_skills: str
    responsibilities: Optional[str]
    qualifications: Optional[str]
    description: str
    status: str

    model_config = ConfigDict(from_attributes=True)


# -----------------------------
# Delete Response
# -----------------------------
class DeleteResponse(BaseModel):
    message: str


# -----------------------------
# Generic API Response
# -----------------------------
class APIResponse(BaseModel):
    success: bool
    message: str