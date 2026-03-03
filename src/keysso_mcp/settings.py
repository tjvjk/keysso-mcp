"""Runtime settings for the Keys.so MCP server."""

from __future__ import annotations

from pathlib import Path
from typing import final

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[2]


@final
class Settings(BaseSettings):
    """Application settings loaded from environment and defaults."""

    api_key: str = Field(alias="KEYSSO_API_KEY", min_length=1)
    base_url: str = "https://api.keys.so"
    timeout: float = 30.0
    default_page: int = 1
    default_per_page: int = 25

    model_config = SettingsConfigDict(
        env_file=ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )
