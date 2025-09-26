"""
Application configuration using environment variables.
"""

import os
from typing import List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    """Application settings."""
    
    # Application
    APP_NAME: str = "DPI Impact Engine"
    VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me-in-production")
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://dpi:dpi_secret@localhost:5432/impact_engine"
    )
    
    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # CORS
    ALLOWED_ORIGINS: List[str] = os.getenv(
        "ALLOWED_ORIGINS", 
        "http://localhost:3000,http://localhost:8000"
    ).split(",")
    
    # ML Settings
    LOAD_ML_MODELS: bool = os.getenv("LOAD_ML_MODELS", "true").lower() == "true"
    MODEL_PATH: str = os.getenv("MODEL_PATH", "./models")
    ANOMALY_THRESHOLD: float = float(os.getenv("ANOMALY_THRESHOLD", "0.1"))
    CONFIDENCE_THRESHOLD: float = float(os.getenv("CONFIDENCE_THRESHOLD", "0.8"))
    
    # Feature flags
    FEATURE_SATELLITE_VALIDATION: bool = os.getenv("FEATURE_SATELLITE_VALIDATION", "false").lower() == "true"
    FEATURE_BLOCKCHAIN_ANCHORING: bool = os.getenv("FEATURE_BLOCKCHAIN_ANCHORING", "true").lower() == "true"
    FEATURE_ML_VALIDATION: bool = os.getenv("FEATURE_ML_VALIDATION", "true").lower() == "true"

# Create settings instance
settings = Settings()
