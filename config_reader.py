from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Bot configuration model."""

    BOT_TOKEN: SecretStr
    """Telegram bot API token."""
    DB_URL: SecretStr
    """Database connection URL."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


config = Config()
