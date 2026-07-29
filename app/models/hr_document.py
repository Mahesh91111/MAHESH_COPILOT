"""
=========================================================
HR Document Model
AI HR Copilot
=========================================================
"""

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    Boolean
)

from sqlalchemy.sql import func

from app.core.database import Base


class HRDocument(Base):
    __tablename__ = "hr_documents"

    # --------------------------------------------------
    # Primary Key
    # --------------------------------------------------

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # --------------------------------------------------
    # Document Information
    # --------------------------------------------------

    document_name = Column(
        String(255),
        nullable=False
    )

    original_filename = Column(
        String(255),
        nullable=False
    )

    file_path = Column(
        String(500),
        nullable=False
    )

    file_type = Column(
        String(20),
        nullable=False
    )

    file_size = Column(
        Integer,
        nullable=True
    )

    # --------------------------------------------------
    # Document Metadata
    # --------------------------------------------------

    title = Column(
        String(255),
        nullable=True
    )

    description = Column(
        Text,
        nullable=True
    )

    category = Column(
        String(100),
        nullable=True
    )

    # --------------------------------------------------
    # RAG Processing
    # --------------------------------------------------

    total_pages = Column(
        Integer,
        default=0
    )

    total_chunks = Column(
        Integer,
        default=0
    )

    embedding_model = Column(
        String(100),
        nullable=True
    )

    pinecone_namespace = Column(
        String(100),
        nullable=True
    )

    is_processed = Column(
        Boolean,
        default=False
    )

    processing_status = Column(
        String(30),
        default="PENDING"
    )

    # Values:
    # PENDING
    # PROCESSING
    # COMPLETED
    # FAILED

    # --------------------------------------------------
    # Uploaded By
    # --------------------------------------------------

    uploaded_by = Column(
        String(100),
        nullable=True
    )

    # --------------------------------------------------
    # Audit Columns
    # --------------------------------------------------

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )