from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Running Log API"
    database_url: str = "sqlite:///./runs.db"

    model_config = {"env_prefix": "RUNNING_LOG_"}


settings = Settings()