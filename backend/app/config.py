"""Environment-backed settings for the prototype."""
from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    app_env: str
    allowed_origins: tuple[str, ...]
    ai_provider: str
    real_providers_enabled: bool
    budget_db_path: str
    daily_budget_usd: str
    max_request_budget_usd: str

def _as_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}

def get_settings() -> Settings:
    origins = tuple(x.strip() for x in os.getenv(
        "ALLOWED_ORIGINS", "http://localhost:5500,http://127.0.0.1:5500"
    ).split(",") if x.strip())
    return Settings(
        app_env=os.getenv("APP_ENV", "development"),
        allowed_origins=origins,
        ai_provider=os.getenv("AI_PROVIDER", "demo").strip().lower(),
        real_providers_enabled=_as_bool(os.getenv("REAL_PROVIDERS_ENABLED", "false")),
        budget_db_path=os.getenv("BUDGET_DB_PATH", "./data/ai_usage.sqlite3"),
        daily_budget_usd=os.getenv("DAILY_BUDGET_USD", "1.00"),
        max_request_budget_usd=os.getenv("MAX_REQUEST_BUDGET_USD", "0.10"),
    )
