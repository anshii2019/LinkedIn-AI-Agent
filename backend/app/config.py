from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    OLLAMA_HOST: str = "http://localhost:11434"   # if local
    LLM_PROVIDER: str = "ollama"                  # or 'groq'/'together'
    LLM_MODEL: str = "llama3.1:8b"
    LINKEDIN_CLIENT_ID: str
    LINKEDIN_CLIENT_SECRET: str
    LINKEDIN_REDIRECT_URI: str
    REDIS_URL: str = "redis://localhost:6379/0"

settings = Settings()
