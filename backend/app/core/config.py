"""
Application configuration using environment variables.

We keep this minimal and explicit for an educational project.
"""

from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator


class Settings(BaseSettings):
    # API
    api_v1_prefix: str = "/api/v1"

    # Database
    # Example: postgresql+psycopg2://mobyar:mobyar@db:5432/mobyar
    database_url: str = "postgresql+psycopg2://mobyar:mobyar@db:5432/mobyar"

    # JWT
    # Required: set JWT_SECRET_KEY in the environment or .env (no default on purpose)
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24  # 24 hours

    # CORS
    cors_origins: List[str] = ["http://localhost:5173"]

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @field_validator("jwt_secret_key")
    @classmethod
    def check_jwt_secret(cls, v: str) -> str:
        """Refuse to start with a placeholder or weak JWT secret."""
        if v.strip().upper().startswith("CHANGE_ME") or len(v) < 32:
            raise ValueError(
                "JWT_SECRET_KEY must be set to a random string of at least 32 characters. "
                "Generate one with: python -c \"import secrets; print(secrets.token_urlsafe(48))\""
            )
        return v

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        """
        Allow either:
        - a JSON array string: '["http://localhost:5173"]'
        - a comma separated string: "http://localhost:5173,http://127.0.0.1:5173"
        - a python list
        """
        if isinstance(v, list):
            return v
        if isinstance(v, str):
            v = v.strip()
            if v.startswith("["):
                # JSON style
                import json
                return json.loads(v)
            return [item.strip() for item in v.split(",") if item.strip()]
        return ["http://localhost:5173"]


settings = Settings()
