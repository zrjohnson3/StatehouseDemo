"""Configuration settings for the RI Statehouse AI Demo backend."""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # API Keys
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Models
    embedding_model: str = "text-embedding-3-small"
    llm_model: str = "gpt-4o-mini"
    
    # Vector Store
    chroma_persist_directory: str = "./data/chroma_db"
    collection_name: str = "ri_legislative_docs"
    
    # Document Processing
    chunk_size: int = 1000
    chunk_overlap: int = 200
    
    # Retrieval
    top_k_results: int = 4
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
