import os


def get_base_url():                                          # откуда тесты возьмут адрес стенда
    return os.environ.get("BASE_URL", "https://prod.example.com")


def test_base_url_default(monkeypatch):
    monkeypatch.delenv("BASE_URL", raising=False)            # Arrange: убираем переменную
    assert get_base_url() == "https://prod.example.com"      # Assert: взялся адрес по умолчанию


def test_base_url_from_env(monkeypatch):
    monkeypatch.setenv("BASE_URL", "https://staging.example.com")   # Arrange: ставим staging
    assert get_base_url() == "https://staging.example.com"          # Assert: взялся staging