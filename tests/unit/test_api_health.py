from fastapi.testclient import TestClient

from services.api.config import Settings
from services.api.main import create_app


def test_health_endpoint_returns_service_status():
    client = TestClient(create_app(Settings(app_name="test-api")))

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "test-api"}


def test_settings_load_app_name_from_environment(monkeypatch):
    monkeypatch.setenv("APP_NAME", "configured-api")

    settings = Settings()

    assert settings.app_name == "configured-api"
