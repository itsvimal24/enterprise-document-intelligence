from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        case_sensitive=False, extra="ignore", env_file=".env", env_file_encoding="utf-8"
    )

    app_name: str = "enterprise-document-intelligence"
    app_env: str = "development"
    log_level: str = "INFO"
    database_url: str = (
        "postgresql+psycopg://app:change-me-local-only@localhost:5432/document_intelligence"
    )
