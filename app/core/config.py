from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Boleteria"
    database_url: str = "sqlite:///./boleteria.db"
    admin_token: str = "change-me"


@lru_cache
def get_settings() -> Settings:
    return Settings()
