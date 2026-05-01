from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # App
    app_name: str = "Kakehashi"
    debug: bool = False
    secret_key: str = Field(default="change-me-in-production")
    allowed_origins: list[str] = ["http://localhost:3000"]

    # Database
    database_url: str = "postgresql+asyncpg://kakehashi:kakehashi@localhost:5432/kakehashi"
    database_url_sync: str = "postgresql://kakehashi:kakehashi@localhost:5432/kakehashi"

    # Redis / Celery
    redis_url: str = "redis://localhost:6379/0"
    celery_broker_url: str = "redis://localhost:6379/1"
    celery_result_backend: str = "redis://localhost:6379/2"

    # Backlog
    backlog_space: str = ""
    backlog_api_key: str = ""

    # Redmine
    redmine_url: str = ""
    redmine_api_key: str = ""

    # GitHub
    github_token: str = ""
    github_app_id: str = ""
    github_private_key: str = ""

    # GitLab
    gitlab_url: str = "https://gitlab.com"
    gitlab_token: str = ""

    # Model Gateway (ollama-control-plane)
    model_gateway_url: str = "https://ocp.pontium.org"
    model_gateway_api_key: str = ""  # OCP_API_KEY
    model_planner: str = "qwen2.5-coder:14b"
    model_coder: str = "qwen2.5-coder:14b"
    model_fallback: str = "qwen2.5-coder:14b"

    # Slack
    slack_bot_token: str = ""
    slack_signing_secret: str = ""

    # Job settings
    job_timeout_seconds: int = 3600
    job_max_retries: int = 3


settings = Settings()
