from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(case_sensitive=False, extra="ignore")

    app_name: str = "enterprise-document-intelligence"
    app_env: str = "development"
    log_level: str = "INFO"
