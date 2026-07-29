"""
=========================================================
Offer API
AI HR Copilot
=========================================================
"""

from datetime import date

from fastapi import (
    APIRouter,
    Depends,
    Query,
    status
)

from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.offer_service import OfferService

router = APIRouter(
    prefix="/offer",
    tags=["Offer Letter"]
)


# ==========================================================
# Generate Offer Letter
# ==========================================================

@router.post(
    "/generate/{resume_id}/{job_id}",
    status_code=status.HTTP_201_CREATED
)
def generate_offer_letter(
    resume_id: int,
    job_id: int,
    joining_date: date,
    company_name: str,
    hr_name: str,
    db: Session = Depends(get_db)
):
    """
    Generate Offer Letter using Groq
    """

    return OfferService.generate_offer_letter(
        resume_id=resume_id,
        job_id=job_id,
        joining_date=joining_date,
        company_name=company_name,
        hr_name=hr_name,
        db=db
    )


# ==========================================================
# Get Offer By ID
# ==========================================================

@router.get(
    "/{offer_id}",
    status_code=status.HTTP_200_OK
)
def get_offer(
    offer_id: int,
    db: Session = Depends(get_db)
):
    """
    Get Offer by ID
    """

    return OfferService.get_offer_by_id(
        offer_id=offer_id,
        db=db
    )


# ==========================================================
# Get All Offers
# ==========================================================

@router.get(
    "/",
    status_code=status.HTTP_200_OK
)
def get_all_offers(
    db: Session = Depends(get_db)
):
    """
    Get all generated offer letters
    """

    return OfferService.get_all_offers(
        db=db
    )


# ==========================================================
# Update Offer Status
# ==========================================================

@router.put(
    "/status/{offer_id}",
    status_code=status.HTTP_200_OK
)
def update_offer_status(
    offer_id: int,
    status_value: str,
    db: Session = Depends(get_db)
):
    """
    Update Offer Status

    Example:
    GENERATED
    SENT
    ACCEPTED
    REJECTED
    """

    return OfferService.update_offer_status(
        offer_id=offer_id,
        status_value=status_value,
        db=db
    )


# ==========================================================
# Delete Offer
# ==========================================================

@router.delete(
    "/{offer_id}",
    status_code=status.HTTP_200_OK
)
def delete_offer(
    offer_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete Offer
    """

    return OfferService.delete_offer(
        offer_id=offer_id,
        db=db
    )


# ==========================================================
# Search Offer By Candidate
# ==========================================================

@router.get(
    "/candidate/search",
    status_code=status.HTTP_200_OK
)
def search_candidate(
    candidate_name: str = Query(...),
    db: Session = Depends(get_db)
):
    """
    Search Offer by Candidate Name
    """

    return OfferService.search_offer_by_candidate(
        candidate_name=candidate_name,
        db=db
    )


# ==========================================================
# Get Offers By Status
# ==========================================================

@router.get(
    "/status/filter",
    status_code=status.HTTP_200_OK
)
def offers_by_status(
    status_value: str = Query(...),
    db: Session = Depends(get_db)
):
    """
    Filter Offers

    Example

    GENERATED

    SENT

    ACCEPTED

    REJECTED
    """

    return OfferService.get_offers_by_status(
        status_value=status_value,
        db=db
    )