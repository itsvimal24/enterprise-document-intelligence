from fastapi import FastAPI

from services.api.config import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create the API application with the supplied runtime settings."""
    app_settings = settings if settings is not None else Settings()
    app = FastAPI(title=app_settings.app_name)

    @app.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok", "service": app_settings.app_name}

    return app


app = create_app()
