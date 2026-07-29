from sqlalchemy import Column, Integer, String, Text, DateTime

from sqlalchemy import func

from app.core.database import Base

class Resume(Base):
    __tablename__ = "resumes"
    
    id =  Column(Integer , primary_key=True, index=True)
    candidate_name =  Column(String(225), nullable=True)
    email  =  Column(String(225),nullable=True)
    phone =  Column(String(225),nullable=True)
    total_experience = Column(String(100),nullable=True)
    skills = Column(Text,nullable=True)
    education =  Column(Text, nullable=True)
    resume_text =  Column(Text,nullable=True)
    ai_summary = Column(Text,nullable=True)
    resume_score =  Column(Integer,nullable=True)
    file_name  =  Column(Text,nullable=True)
    
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    
    updated_at = Column(
        DateTime(timezone=True),
        server_default= func.now(),
        onupdate= func.now()
    )