from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    admin_email: str
    app_name: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Old way of defining config
    # class Config:
    #     env_file = ".env"

    model_config = SettingsConfigDict(env_file="authServer/.env",env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings.model_validate({})
