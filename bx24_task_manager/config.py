from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    bx24_url: str = Field(default="", validation_alias="BX24_URL")
    bx24_group_id: str = Field(default="", validation_alias="BX24_GROUP_ID")

    @property
    def is_configured(self) -> bool:
        return bool(self.bx24_url and self.bx24_group_id)


@lru_cache
def get_settings() -> Settings:
    return Settings()
