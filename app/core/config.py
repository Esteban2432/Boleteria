from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Boleteria"
    database_url: str = "sqlite:///./boleteria.db"
    # legacy static token (optional)
    admin_token: str = "change-me"

    # admin credentials for login (change in .env in production)
    admin_username: str = "admin"
    admin_password: str = "admin"

    # JWT settings
    jwt_secret: str = "change-me-secret"
    jwt_algorithm: str = "HS256"
    jwt_expiration_minutes: int = 60


@lru_cache
def get_settings() -> Settings:
    return Settings()
