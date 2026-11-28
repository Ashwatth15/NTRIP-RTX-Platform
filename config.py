"""
Application Configuration and Environment Variables Loader.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # API Server
    API_HOST: str = Field(default="0.0.0.0")
    API_PORT: int = Field(default=8000)
    SECRET_KEY: str = Field(default="ntrip-super-secret-key-change-in-production-2026")
    ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=1440) # 24 hours

    # NTRIP Caster Network
    NTRIP_CASTER_HOST: str = Field(default="0.0.0.0")
    NTRIP_CASTER_PORT: int = Field(default=2101)
    NTRIP_CASTER_IDENTIFIER: str = Field(default="MajorProjectCaster")
    NTRIP_OPERATOR: str = Field(default="AcademicRTK")
    NTRIP_COUNTRY: str = Field(default="IND")

    # Database
    DATABASE_URL: str = Field(default="sqlite+aiosqlite:///./ntrip_caster.db")

    # Default Initial Credentials
    ADMIN_USERNAME: str = Field(default="admin")
    ADMIN_PASSWORD: str = Field(default="admin123")
    DEFAULT_MOUNTPOINT: str = Field(default="CAMPUS_BASE")
    DEFAULT_MOUNT_PASS: str = Field(default="basepass123")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
