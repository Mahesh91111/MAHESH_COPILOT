"""
=========================================================
Embedding Service
AI HR Copilot
=========================================================
"""

import os

from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.models.hr_document import HRDocument

from app.rag.loader import DocumentLoader
from app.rag.splitter import DocumentSplitter
from app.rag.pinecone_store import PineconeStore


class EmbeddingService:

    UPLOAD_FOLDER = "uploads/hr_docs"

    @classmethod
    def upload_document(
        cls,
        file: UploadFile,
        db: Session,
        uploaded_by: str = "Admin"
    ):
        """
        Upload HR document.
        """

        os.makedirs(
            cls.UPLOAD_FOLDER,
            exist_ok=True
        )

        file_path = os.path.join(
            cls.UPLOAD_FOLDER,
            file.filename
        )

        with open(file_path, "wb") as f:
            f.write(file.file.read())

        document = HRDocument(

            document_name=file.filename,

            original_filename=file.filename,

            file_path=file_path,

            file_type=file.filename.split(".")[-1],

            file_size=os.path.getsize(file_path),

            processing_status="PENDING",

            uploaded_by=uploaded_by

        )

        db.add(document)

        db.commit()

        db.refresh(document)

        return document

    @staticmethod
    def create_embeddings(
        document_id: int,
        db: Session
    ):
        """
        Create embeddings for uploaded HR document.
        """

        document = (

            db.query(HRDocument)

            .filter(HRDocument.id == document_id)

            .first()

        )

        if not document:

            raise HTTPException(
                status_code=404,
                detail="Document not found."
            )

        document.processing_status = "PROCESSING"

        db.commit()

        loader = DocumentLoader()

        documents = loader.load_document(
            document.file_path
        )

        splitter = DocumentSplitter()

        chunks = splitter.split_documents(
            documents
        )

        pinecone = PineconeStore()

        namespace = f"hr-doc-{document.id}"

        pinecone.add_documents(
            documents=chunks,
            namespace=namespace
        )

        document.total_pages = len(documents)

        document.total_chunks = len(chunks)

        document.embedding_model = "models/text-embedding-004"

        document.pinecone_namespace = namespace

        document.processing_status = "COMPLETED"

        document.is_processed = True

        db.commit()

        db.refresh(document)

        return {

            "message": "Embeddings created successfully.",

            "document_id": document.id,

            "pages": document.total_pages,

            "chunks": document.total_chunks,

            "namespace": namespace

        }

    @staticmethod
    def process_document(
        file: UploadFile,
        db: Session,
        uploaded_by: str = "Admin"
    ):
        """
        Upload document and immediately
        create embeddings.
        """

        document = EmbeddingService.upload_document(
            file=file,
            db=db,
            uploaded_by=uploaded_by
        )

        return EmbeddingService.create_embeddings(
            document.id,
            db
        )

    @staticmethod
    def get_documents(
        db: Session
    ):

        return (

            db.query(HRDocument)

            .order_by(
                HRDocument.created_at.desc()
            )

            .all()

        )

    @staticmethod
    def get_document(
        document_id: int,
        db: Session
    ):

        document = (

            db.query(HRDocument)

            .filter(
                HRDocument.id == document_id
            )

            .first()

        )

        if not document:

            raise HTTPException(
                status_code=404,
                detail="Document not found."
            )

        return document

    @staticmethod
    def delete_document(
        document_id: int,
        db: Session
    ):

        document = (

            db.query(HRDocument)

            .filter(
                HRDocument.id == document_id
            )

            .first()

        )

        if not document:

            raise HTTPException(
                status_code=404,
                detail="Document not found."
            )

        if document.pinecone_namespace:

            PineconeStore().delete_namespace(
                document.pinecone_namespace
            )

        if os.path.exists(document.file_path):

            os.remove(document.file_path)

        db.delete(document)

        db.commit()

        return {

            "message": "Document deleted successfully."

        }