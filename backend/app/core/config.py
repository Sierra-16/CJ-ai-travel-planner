import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv


load_dotenv(Path(__file__).resolve().parents[1] / ".env")


@dataclass(frozen=True)
class Settings:
	app_name: str = "Travel Agent API"
	app_version: str = "0.1.0"
	api_prefix: str = "/api/v1"
	dashscope_api_key: str = field(default_factory=lambda: os.getenv("DASHSCOPE_API_KEY", ""))
	celery_broker_url: str = field(default_factory=lambda: os.getenv("CELERY_BROKER_URL", "redis://127.0.0.1:6379/0"))
	celery_result_backend: str = field(default_factory=lambda: os.getenv("CELERY_RESULT_BACKEND", "redis://127.0.0.1:6379/1"))


settings = Settings()
