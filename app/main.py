from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.resume import router as resume_router
from app.api.jobs import router as job_router
from app.api.ranking import router as ranking_router
from app.api.interview import router as interview_router
from app.core.config import settings
from app.core.database import Base, engine
import app.models.resume      # noqa: F401
import app.models.job         # noqa: F401
import app.models.ranking     # noqa: F401
import app.models.hr_document # noqa: F401
import app.models.offer       # noqa: F401
import app.models.interview   # noqa: F401
from app.api.offer import router as offer_router
from app.api.hr_chat import router as hr_chat_router

# Creates any missing tables without touching existing ones
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.APP_NAME)

app.include_router(health_router)
app.include_router(resume_router)
app.include_router(job_router)
app.include_router(ranking_router)
app.include_router(interview_router)
app.include_router(offer_router)
app.include_router(hr_chat_router)
