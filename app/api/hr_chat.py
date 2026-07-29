"""
=========================================================
HR Chat API
AI HR Copilot
=========================================================
"""

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    Query,
    status,
    HTTPException
)

from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.config import settings


router = APIRouter(
    prefix="/hr-chat",
    tags=["HR Policy Chatbot"]
)


def get_rag_service():
    """Lazy-load RAGService only when needed."""
    from app.services.rag_service import RAGService
    return RAGService()


def get_embedding_service():
    """Lazy-load EmbeddingService only when needed."""
    from app.services.embedding_service import EmbeddingService
    return EmbeddingService


# ==========================================================
# Upload HR Policy Document
# ==========================================================

@router.post("/upload", status_code=status.HTTP_201_CREATED)
def upload_hr_document(
    file: UploadFile = File(...),
    uploaded_by: str = Query(default="Admin"),
    db: Session = Depends(get_db)
):
    """Upload HR policy document"""
    EmbeddingService = get_embedding_service()
    return EmbeddingService.upload_document(file=file, db=db, uploaded_by=uploaded_by)


# ==========================================================
# Upload + Create Embeddings
# ==========================================================

@router.post("/process", status_code=status.HTTP_201_CREATED)
def process_hr_document(
    file: UploadFile = File(...),
    uploaded_by: str = Query(default="Admin"),
    db: Session = Depends(get_db)
):
    """Upload document and immediately create Pinecone embeddings."""
    EmbeddingService = get_embedding_service()
    return EmbeddingService.process_document(file=file, db=db, uploaded_by=uploaded_by)


# ==========================================================
# Create Embeddings
# ==========================================================

@router.post("/embeddings/{document_id}", status_code=status.HTTP_200_OK)
def create_embeddings(
    document_id: int,
    db: Session = Depends(get_db)
):
    """Create embeddings for uploaded document."""
    EmbeddingService = get_embedding_service()
    return EmbeddingService.create_embeddings(document_id=document_id, db=db)


# ==========================================================
# Ask HR Chatbot
# ==========================================================

@router.post("/ask", status_code=status.HTTP_200_OK)
def ask_question(
    question: str,
    namespace: str = "hr-policy"
):
    """Ask HR Policy chatbot."""
    rag_service = get_rag_service()
    return rag_service.ask_question(question=question, namespace=namespace)


# ==========================================================
# Chat
# ==========================================================

@router.post("/chat", status_code=status.HTTP_200_OK)
def chat(
    question: str,
    namespace: str = "hr-policy"
):
    """HR Chat."""
    rag_service = get_rag_service()
    return rag_service.chat(question=question, namespace=namespace)


# ==========================================================
# Answer with Citations
# ==========================================================

@router.post("/citation", status_code=status.HTTP_200_OK)
def answer_with_citations(
    question: str,
    namespace: str = "hr-policy"
):
    """Answer with document citations."""
    rag_service = get_rag_service()
    return rag_service.answer_with_citations(question=question, namespace=namespace)


# ==========================================================
# Retrieve Context
# ==========================================================

@router.get("/context", status_code=status.HTTP_200_OK)
def retrieve_context(
    question: str,
    namespace: str = "hr-policy"
):
    """Retrieve relevant chunks from Pinecone."""
    rag_service = get_rag_service()
    return rag_service.retrieve_context(question=question, namespace=namespace)


# ==========================================================
# Summarize HR Document
# ==========================================================

@router.post("/summary", status_code=status.HTTP_200_OK)
def summarize_document(
    question: str,
    namespace: str = "hr-policy"
):
    """Summarize HR policy."""
    rag_service = get_rag_service()
    return rag_service.summarize_document(question=question, namespace=namespace)


# ==========================================================
# Generate FAQs
# ==========================================================

@router.post("/faq", status_code=status.HTTP_200_OK)
def generate_faq(
    question: str,
    namespace: str = "hr-policy"
):
    """Generate FAQs from HR policy."""
    rag_service = get_rag_service()
    return rag_service.generate_faq(question=question, namespace=namespace)


# ==========================================================
# Get All Uploaded Documents
# ==========================================================

@router.get("/documents", status_code=status.HTTP_200_OK)
def get_documents(db: Session = Depends(get_db)):
    """List all HR documents."""
    EmbeddingService = get_embedding_service()
    return EmbeddingService.get_documents(db=db)


# ==========================================================
# Get Single Document
# ==========================================================

@router.get("/documents/{document_id}", status_code=status.HTTP_200_OK)
def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """Get document by ID."""
    EmbeddingService = get_embedding_service()
    return EmbeddingService.get_document(document_id=document_id, db=db)


# ==========================================================
# Delete Document
# ==========================================================

@router.delete("/documents/{document_id}", status_code=status.HTTP_200_OK)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """Delete document from MySQL, uploads folder, and Pinecone."""
    EmbeddingService = get_embedding_service()
    return EmbeddingService.delete_document(document_id=document_id, db=db)


# ==========================================================
# Health Check
# ==========================================================

@router.get("/health", status_code=status.HTTP_200_OK)
def health():
    """Health check."""
    return {
        "status": "Healthy",
        "rag_available": True,
        "message": "RAG ready. Using local sentence-transformers embeddings."
    }
