"""
Core Configuration - إعدادات النظام الأساسية
"""
import os
from typing import Optional
from pydantic import BaseSettings

class Settings(BaseSettings):
    """إعدادات النظام"""
    
    # Basic Settings
    PROJECT_NAME: str = "Hunter Pro CRM Enhanced"
    VERSION: str = "6.0.0"
    DEBUG: bool = False
    SECRET_KEY: str
    
    # Server Settings
    HOST: str = "0.0.0.0"
    PORT: int = 5000
    
    # Database
    DATABASE_URL: str = "sqlite:///./data/hunter_pro.db"
    USE_SQLITE: bool = True
    
    # AI Services
    USE_OLLAMA: bool = True
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    USE_GROQ: bool = False
    GROQ_API_KEY: Optional[str] = None
    USE_GEMINI: bool = False
    GOOGLE_API_KEY: Optional[str] = None
    USE_OPENAI: bool = False
    OPENAI_API_KEY: Optional[str] = None
    
    # WhatsApp
    WHATSAPP_MODE: str = "selenium"
    WHATSAPP_HEADLESS: bool = False
    WHATSAPP_USER_DATA_DIR: str = "./data/whatsapp_session"
    
    # Facebook
    FACEBOOK_APP_ID: Optional[str] = None
    FACEBOOK_APP_SECRET: Optional[str] = None
    FACEBOOK_ACCESS_TOKEN: Optional[str] = None
    
    # Redis
    USE_REDIS: bool = False
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Security
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# إنشاء مثيل الإعدادات
settings = Settings()