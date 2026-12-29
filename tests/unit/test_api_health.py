from unittest.mock import Mock

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from sqlalchemy.pool import StaticPool

from services.api.config import Settings
from services.api.main import create_app


def test_health_endpoint_returns_service_status():
    engine = create_engine("sqlite+pysqlite:///:memory:", poolclass=StaticPool)
    client = TestClient(create_app(Settings(app_name="test-api"), engine=engine))

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "test-api"}
    engine.dispose()


def test_readiness_endpoint_checks_database_connection():
    engine = create_engine("sqlite+pysqlite:///:memory:", poolclass=StaticPool)
    client = TestClient(create_app(engine=engine))

    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready", "database": "available"}
    engine.dispose()


def test_readiness_endpoint_returns_503_when_database_is_unavailable():
    engine = Mock()
    engine.connect.side_effect = OperationalError("SELECT 1", {}, Exception("database offline"))
    client = TestClient(create_app(engine=engine))

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert response.json() == {"status": "not_ready", "database": "unavailable"}


def test_settings_load_app_name_and_database_url_from_environment(monkeypatch):
    monkeypatch.setenv("APP_NAME", "configured-api")
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")

    settings = Settings()

    assert settings.app_name == "configured-api"
    assert settings.database_url == "sqlite+pysqlite:///:memory:"
