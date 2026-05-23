from __future__ import annotations

from fastapi.testclient import TestClient

from backend.app import app
from backend.config.settings import get_settings


def test_model_status_endpoint(monkeypatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "spark")
    monkeypatch.setenv("ENABLE_MOCK_LLM", "true")
    monkeypatch.setenv("ENABLE_SPARK_FALLBACK", "true")
    monkeypatch.setenv("SPARK_MODEL", "x1")
    monkeypatch.setenv("SPARK_API_PASSWORD", "sk-test-secret-value")
    get_settings.cache_clear()

    response = TestClient(app).get("/api/model/status")
    assert response.status_code == 200
    payload = response.json()
    assert payload["llm_provider"] == "spark"
    assert payload["model"] == "x1"
    assert payload["mock_llm_enabled"] is True
    assert payload["api_password_configured"] is True
    assert "sk-test-secret-value" not in response.text

    get_settings.cache_clear()
