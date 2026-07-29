from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str
    HOST: str
    PORT: int
    DEBUG: bool

    DATABASE_URL: str

    GROQ_API_KEY: str
    MODEL: str = "llama-3.3-70b-versatile"

    PINECONE_API_KEY: str
    PINECONE_INDEX: str
    PINECONE_INDEX_NAME: str = "hr-policy"

    GOOGLE_API_KEY: str = ""  # Optional, not used

    SECRET_KEY: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


settings = Settings()
