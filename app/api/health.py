from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "AI HR Copilot API"
    }


@router.get("/health")
def health():
    return {
        "status": "Healthy"
    }