from pydantic_settings import BaseSettings, SettingsConfigDict
import os

class Settings(BaseSettings):
    openai_api_key: str = "your_openai_api_key_here"
    log_level: str = "INFO"
    chat_history_file: str = "app/storage/history.json"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
