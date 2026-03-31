import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def clear_settings_cache():
    from bx24_task_manager.config import get_settings

    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


class TestAPI:
    def test_health_check(self, monkeypatch):
        monkeypatch.setenv("BX24_URL", "https://example.bitrix24.com/rest/1/test")
        monkeypatch.setenv("BX24_GROUP_ID", "123")

        from bx24_task_manager.api import app

        with TestClient(app) as client:
            response = client.get("/health")
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "healthy"

    def test_health_check_not_configured(self, monkeypatch):
        monkeypatch.setenv("BX24_URL", "")
        monkeypatch.setenv("BX24_GROUP_ID", "")

        from bx24_task_manager.api import app

        with TestClient(app) as client:
            response = client.get("/health")
            assert response.status_code == 200
            data = response.json()
            assert data["configured"] is False
