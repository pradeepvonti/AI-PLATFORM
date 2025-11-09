from __future__ import annotations

from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = Field(
        default="postgresql+psycopg://postgres:postgres@localhost:5432/ai_platform"
    )
    openai_api_key: str = Field(default="sk-placeholder")
    temporal_target_host: str = Field(default="localhost:7233")
    allowed_origins: list[str] = Field(default_factory=lambda: ["http://localhost:4000"])
    environment: str = Field(default="development")

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": False,
    }


@lru_cache()
def get_settings() -> Settings:
    return Settings()
