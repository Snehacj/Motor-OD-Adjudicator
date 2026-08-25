from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    groq_api_key: str = ""
    mem0_api_key: str = ""

    langsmith_api_key: str = ""
    langsmith_tracing: bool = True
    langsmith_project: str = "motor-od-adjudicator"

    app_env: str = "development"
    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()