"""
=========================================================
Interview Question Model
AI HR Copilot
=========================================================
"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Interview(Base):
    __tablename__ = "interviews"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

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

    candidate_name = Column(
        String(150),
        nullable=False
    )

    technical_questions = Column(
        Text,
        nullable=False
    )

    hr_questions = Column(
        Text,
        nullable=False
    )

    coding_questions = Column(
        Text,
        nullable=False
    )

    scenario_questions = Column(
        Text,
        nullable=False
    )

    difficulty = Column(
        String(30),
        default="Medium"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # -----------------------------------
    # Relationships
    # -----------------------------------

    resume = relationship(
        "Resume",
        backref="interviews"
    )

    job = relationship(
        "Job",
        backref="interviews"
    )