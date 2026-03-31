from unittest.mock import MagicMock, patch

import pytest


@pytest.fixture(autouse=True)
def clear_settings_cache():
    from bx24_task_manager.config import get_settings

    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


class TestBitrix24Client:
    @pytest.fixture
    def mock_settings(self, monkeypatch):
        monkeypatch.setenv("BX24_URL", "https://example.bitrix24.com/rest/1/test")
        monkeypatch.setenv("BX24_GROUP_ID", "123")

        from bx24_task_manager.config import get_settings

        return get_settings()

    @pytest.fixture
    def client(self, mock_settings):
        with patch("bx24_task_manager.bitrix24_client.Bitrix24") as MockBitrix24:
            MockBitrix24.return_value = MagicMock()

            from bx24_task_manager.bitrix24_client import Bitrix24Client

            return Bitrix24Client(mock_settings)

    def test_get_stages(self, client):
        mock_result = {"s1": {"ID": "1", "TITLE": "Stage 1"}}
        client.bx24.callMethod.return_value = mock_result

        result = client.get_stages()

        assert result == mock_result

    def test_get_tasks_empty_response(self, client):
        client.bx24.callMethod.return_value = {}

        result = client.get_tasks("1")

        assert result == []

    def test_get_tasks_with_pagination(self, client):
        first_batch = [{"id": str(i)} for i in range(100)]
        second_batch = [{"id": "100"}, {"id": "101"}]
        client.bx24.callMethod.side_effect = [
            {"tasks": first_batch},
            {"tasks": second_batch},
        ]

        result = client.get_tasks("1")

        assert len(result) == 102

    def test_get_task_tags(self, client):
        client.bx24.callMethod.return_value = ["tag1", "tag2"]

        result = client.get_task_tags("1")

        assert result == ["tag1", "tag2"]

    def test_get_task_tags_empty(self, client):
        client.bx24.callMethod.return_value = None

        result = client.get_task_tags("1")

        assert result == []
