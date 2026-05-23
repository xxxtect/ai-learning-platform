from __future__ import annotations

from backend.config.settings import Settings
from backend.services.spark_wrapper import SparkWrapper


def test_spark_wrapper_mock_mode() -> None:
    wrapper = SparkWrapper(settings=Settings(enable_mock_llm=True, spark_api_password=""))
    response = wrapper.generate([{"role": "user", "content": "请解释 RAG"}])
    assert response["model_provider"] == "mock"
    assert response["model_name"] == "mock"
    assert "RAG" in response["content"]


def test_spark_wrapper_missing_config() -> None:
    wrapper = SparkWrapper(
        settings=Settings(
            enable_mock_llm=False,
            enable_spark_fallback=True,
            spark_app_id="",
            spark_api_key="",
            spark_api_secret="",
            spark_api_password="",
        )
    )
    health = wrapper.health_check()
    assert health["ok"] is False
    assert health["message"] == "Spark config incomplete"


def test_generate_json_extracts_json() -> None:
    wrapper = SparkWrapper(settings=Settings(enable_mock_llm=True))

    wrapper.generate = lambda *args, **kwargs: {  # type: ignore[method-assign]
        "content": '{"pass": true, "score": 91}',
        "model_provider": "mock",
        "model_name": "mock",
        "fallback_used": False,
        "raw": {},
    }
    parsed = wrapper.generate_json([{"role": "user", "content": "json"}])
    assert parsed["pass"] is True
    assert parsed["score"] == 91

    wrapper.generate = lambda *args, **kwargs: {  # type: ignore[method-assign]
        "content": "```json\n{\"pass\": false, \"score\": 70}\n```",
        "model_provider": "mock",
        "model_name": "mock",
        "fallback_used": True,
        "raw": {},
    }
    parsed_block = wrapper.generate_json([{"role": "user", "content": "json"}])
    assert parsed_block["pass"] is False
    assert parsed_block["score"] == 70
    assert parsed_block["fallback_used"] is True
