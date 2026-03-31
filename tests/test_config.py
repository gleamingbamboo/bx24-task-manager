import pytest


@pytest.fixture(autouse=True)
def clear_settings_cache():
    from bx24_task_manager.config import get_settings

    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


class TestConfig:
    def test_settings_loads_from_env(self, monkeypatch):
        monkeypatch.setenv("BX24_URL", "https://example.bitrix24.com/rest/1/test")
        monkeypatch.setenv("BX24_GROUP_ID", "123")

        from bx24_task_manager.config import get_settings

        settings = get_settings()
        assert settings.bx24_url == "https://example.bitrix24.com/rest/1/test"
        assert settings.bx24_group_id == "123"

    def test_settings_not_configured_empty(self, monkeypatch):
        monkeypatch.setenv("BX24_URL", "")
        monkeypatch.setenv("BX24_GROUP_ID", "")

        from bx24_task_manager.config import get_settings

        settings = get_settings()
        assert not settings.is_configured

    def test_settings_is_configured(self, monkeypatch):
        monkeypatch.setenv("BX24_URL", "https://example.bitrix24.com/rest/1/test")
        monkeypatch.setenv("BX24_GROUP_ID", "123")

        from bx24_task_manager.config import get_settings

        settings = get_settings()
        assert settings.is_configured

    def test_validation_alias_works(self, monkeypatch):
        monkeypatch.setenv("BX24_URL", "https://test.example.com/rest/1/abc")
        monkeypatch.setenv("BX24_GROUP_ID", "999")

        from bx24_task_manager.config import get_settings

        settings = get_settings()
        assert settings.bx24_url == "https://test.example.com/rest/1/abc"
        assert settings.bx24_group_id == "999"
