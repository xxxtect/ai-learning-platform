from __future__ import annotations

from fastapi import APIRouter

from backend.config.settings import get_settings, spark_config_loaded
from backend.services.spark_wrapper import SparkWrapper


router = APIRouter(prefix="/api/model", tags=["model"])


@router.get("/status")
def model_status() -> dict:
    settings = get_settings()
    health = SparkWrapper(settings=settings).health_check()
    return {
        "llm_provider": settings.llm_provider,
        "model": settings.spark_model,
        "mock_llm_enabled": settings.enable_mock_llm,
        "fallback_enabled": settings.enable_spark_fallback,
        "spark_config_loaded": spark_config_loaded(),
        "api_base": settings.spark_api_base,
        "app_id_configured": bool(settings.spark_app_id),
        "api_key_configured": bool(settings.spark_api_key),
        "api_secret_configured": bool(settings.spark_api_secret),
        "api_password_configured": bool(settings.spark_api_password),
        "health": health,
    }
