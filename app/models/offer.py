"""
=========================================================
Offer Letter Model
AI HR Copilot
=========================================================
"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Offer(Base):
    __tablename__ = "offers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # -----------------------------
    # Foreign Keys
    # -----------------------------
    resume_id = Column(
        Integer,
        ForeignKey("resumes.id"),
        nullable=False
    )

    job_id = Column(
        Integer,
        ForeignKey("jobs.id"),
        nullable=False
    )

    # -----------------------------
    # Candidate Information
    # -----------------------------
    candidate_name = Column(
        String(150),
        nullable=False
    )

    email = Column(
        String(150),
        nullable=False
    )

    phone = Column(
        String(20),
        nullable=True
    )

    # -----------------------------
    # Job Information
    # -----------------------------
    designation = Column(
        String(150),
        nullable=False
    )

    department = Column(
        String(100),
        nullable=False
    )

    location = Column(
        String(100),
        nullable=True
    )

    employment_type = Column(
        String(50),
        default="Full-Time"
    )

    # -----------------------------
    # Compensation
    # -----------------------------
    salary = Column(
        String(100),
        nullable=False
    )

    joining_date = Column(
        Date,
        nullable=False
    )

    # -----------------------------
    # Offer Details
    # -----------------------------
    offer_status = Column(
        String(30),
        default="PENDING"
    )

    offer_letter = Column(
        Text,
        nullable=False
    )

    pdf_path = Column(
        String(255),
        nullable=True
    )

    docx_path = Column(
        String(255),
        nullable=True
    )

    # -----------------------------
    # Audit Columns
    # -----------------------------
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # -----------------------------
    # Relationships
    # -----------------------------
    resume = relationship(
        "Resume",
        backref="offers"
    )

    job = relationship(
        "Job",
        backref="offers"
    )