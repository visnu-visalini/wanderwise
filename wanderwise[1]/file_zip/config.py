"""
Configuration management for WanderWise+
"""
import os
from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Settings(BaseSettings):
    """Application settings with environment variable support"""
    
    # API Keys
    foursquare_api_key: Optional[str] = Field(None, env="FOURSQUARE_API_KEY")
    google_places_api_key: Optional[str] = Field(None, env="GOOGLE_PLACES_API_KEY")
    openweather_api_key: Optional[str] = Field(None, env="OPENWEATHER_API_KEY")
    openai_api_key: Optional[str] = Field(None, env="OPENAI_API_KEY")
    deepseek_api_key: Optional[str] = Field(None, env="DEEPSEEK_API_KEY")
    deepseek_base_url: str = Field("https://api.deepseek.com/v1", env="DEEPSEEK_BASE_URL")

    # Places API Provider Selection
    places_provider: str = Field("foursquare", env="PLACES_PROVIDER")  # foursquare, google, openstreetmap
    
    # Application
    app_secret_key: str = Field("wanderwise-secret-key", env="APP_SECRET_KEY")
    debug: bool = Field(False, env="DEBUG")
    
    # Database
    database_url: str = Field("sqlite:///wanderwise.db", env="DATABASE_URL")
    
    # Default Settings
    default_language: str = Field("en", env="DEFAULT_LANGUAGE")
    default_radius: int = Field(1000, env="DEFAULT_RADIUS")
    max_results: int = Field(20, env="MAX_RESULTS")
    
    # Ollama Configuration
    ollama_base_url: str = Field("http://localhost:11434", env="OLLAMA_BASE_URL")
    ollama_model: str = Field("llama3", env="OLLAMA_MODEL")
    
    # Cache Settings
    cache_ttl: int = Field(3600, env="CACHE_TTL")
    enable_cache: bool = Field(True, env="ENABLE_CACHE")
    
    # Voice Settings
    voice_language: str = Field("en", env="VOICE_LANGUAGE")
    voice_speed: int = Field(150, env="VOICE_SPEED")

    # DeepSeek AI Settings
    deepseek_api_key: str = Field("your_deepseek_api_key_here", env="DEEPSEEK_API_KEY")
    deepseek_base_url: str = Field("https://api.deepseek.com/v1", env="DEEPSEEK_BASE_URL")

    # Embedding Model
    embedding_model: str = "all-MiniLM-L6-v2"
    
    # FAISS Settings
    faiss_index_path: str = "data/faiss_index"
    
    # Supported Languages
    supported_languages: list = [
        "en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh"
    ]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()


class Paths:
    """Application paths configuration"""
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    CACHE_DIR = os.path.join(DATA_DIR, "cache")
    EXPORTS_DIR = os.path.join(DATA_DIR, "exports")
    UPLOADS_DIR = os.path.join(DATA_DIR, "uploads")
    MODELS_DIR = os.path.join(DATA_DIR, "models")
    
    @classmethod
    def ensure_directories(cls):
        """Create necessary directories if they don't exist"""
        for attr_name in dir(cls):
            if attr_name.endswith('_DIR') and not attr_name.startswith('_'):
                path = getattr(cls, attr_name)
                os.makedirs(path, exist_ok=True)


# Ensure directories exist
Paths.ensure_directories()
