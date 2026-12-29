from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import Engine, text
from sqlalchemy.exc import SQLAlchemyError

from services.api.config import Settings
from services.api.db.session import create_database_engine


def create_app(settings: Settings | None = None, engine: Engine | None = None) -> FastAPI:
    """Create the API application with a lazily initialized database engine."""
    app_settings = settings if settings is not None else Settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        yield
        if app.state.engine is not None:
            app.state.engine.dispose()

    app = FastAPI(title=app_settings.app_name, lifespan=lifespan)
    app.state.engine = engine
    app.state.database_url = app_settings.database_url

    def get_engine() -> Engine:
        if app.state.engine is None:
            app.state.engine = create_database_engine(app.state.database_url)
        return app.state.engine

    @app.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok", "service": app_settings.app_name}

    @app.get("/health/ready", tags=["health"], response_model=None)
    def readiness() -> dict[str, str] | JSONResponse:
        try:
            with get_engine().connect() as connection:
                connection.execute(text("SELECT 1"))
        except SQLAlchemyError:
            return JSONResponse(
                status_code=503,
                content={"status": "not_ready", "database": "unavailable"},
            )

        return {"status": "ready", "database": "available"}

    return app


app = create_app()
