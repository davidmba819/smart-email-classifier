
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    DATABASE_URL: str

    GOOGLE_CLIENT_SECRETS_FILE: Path = (
        BASE_DIR / "secrets" / "google_oauth_client.json"
    )

    GOOGLE_REDIRECT_URI: str = "http://localhost:8000/auth/google/callback"

    GOOGLE_SCOPES: list[str] = [
        "https://www.googleapis.com/auth/gmail.modify"
    ]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
