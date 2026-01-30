"""Application configuration using pydantic-settings."""

from __future__ import annotations

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed configuration loaded from env and optional .env file."""

    model_config = SettingsConfigDict(env_prefix="TX2G_", env_file=".env")

    project_name: str = "tx2g-wikipedia"
    input_dir: Path = Field(default=Path("data/raw"), description="Input text dir")
    output_dir: Path = Field(default=Path("outputs"), description="Output dir")
    graph_path: Path = Field(default=Path("outputs/graph.ttl"), description="TTL")
    mode: str = Field(default="rules", description="rules or llm")
    log_level: str = Field(default="INFO", description="Logging level")


def get_settings() -> Settings:
    """Return cached settings instance."""

    return Settings()
