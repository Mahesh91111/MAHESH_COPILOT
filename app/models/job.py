from sqlalchemy import(
    Column,
    Integer,
    String,
    Text,
    DateTime
)
from sqlalchemy.sql import func
from app.core.database import Base


class Job(Base):
    __tablename__ = "jobs"
    
    id =  Column(Integer,primary_key=True,index = True)
    job_title  =  Column(String(200),nullable=True)
    department =  Column(String(250),nullable=True)
    location =  Column(String(250), nullable=True)
    
    
    employment_type = Column(
        String(80),
        default = "Full-Time"
    )
    
    experience = Column(String(250),nullable=True)
    salary =  Column(String(100),nullable=True)
    required_skills = Column(Text,nullable=True)
    responsibilities = Column(Text,nullable=True)
    qualifications = Column(Text,nullable=True)
    description = Column(Text,nullable=True)
    
    status = Column(
        String(250),
        default = "OPEN"
    )
    
    created_at = Column(
        DateTime(timezone=True),
        server_default = func.now()
    )
    
    updated_at = Column(
        DateTime(timezone=True),
        server_default= func.now(),
        onupdate = func.now()
    )
    
    

