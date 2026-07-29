import os
import shutil
from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.resume_schema import ResumeCreate, ResumeResponse
from app.schemas.response_schema import APIResponse
from app.services.parser_service import ResumeParser
from app.services.groq_service import GroqService
from app.services.resume_service import ResumeService

router = APIRouter(
    prefix="/resume",
    tags=["Resume Management"]
)

UPLOAD_DIR = "uploads/resumes"
Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)


@router.post(
    "/upload",
    response_model=APIResponse,
    status_code=status.HTTP_201_CREATED
)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload Resume
    Supported Formats:
    - PDF
    - DOCX
    """

    if not file.filename.lower().endswith((".pdf", ".docx")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported."
        )

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Parse Resume
    resume_text = ResumeParser.parse_resume(file_path)

    # Analyze using Groq
    groq_service = GroqService()
    analysis = groq_service.analyze_resume(resume_text)

    # Create Schema Object
    resume_data = ResumeCreate(
        candidate_name=analysis.get("candidate_name"),
        email=analysis.get("email"),
        phone=analysis.get("phone"),
        total_experience=analysis.get("experience"),
        skills=", ".join(analysis.get("skills", [])),
        education=", ".join(analysis.get("education", [])),
        resume_text=resume_text,
        ai_summary=analysis.get("summary"),
        resume_score=analysis.get("resume_score"),
        file_name=file.filename
    )

    # Save to Database
    resume = ResumeService.create_resume(db, resume_data)

    return APIResponse(
        success=True,
        message="Resume uploaded successfully.",
        data=ResumeResponse.model_validate(resume)
    )


@router.get(
    "/{resume_id}",
    response_model=APIResponse
)
def get_resume(
    resume_id: int,
    db: Session = Depends(get_db)
):
    """
    Get Resume by ID
    """

    resume = ResumeService.get_resume(db, resume_id)

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return APIResponse(
        success=True,
        message="Resume fetched successfully.",
        data=ResumeResponse.model_validate(resume)
    )


@router.get(
    "/",
    response_model=APIResponse
)
def get_all_resumes(
    db: Session = Depends(get_db)
):
    """
    Get All Resumes
    """

    resumes = ResumeService.get_all_resumes(db)

    return APIResponse(
        success=True,
        message="Resumes fetched successfully.",
        data=[
            ResumeResponse.model_validate(resume)
            for resume in resumes
        ]
    )


@router.delete(
    "/{resume_id}",
    response_model=APIResponse
)
def delete_resume(
    resume_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete Resume
    """

    resume = ResumeService.delete_resume(db, resume_id)

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return APIResponse(
        success=True,
        message="Resume deleted successfully.",
        data=None
    )

