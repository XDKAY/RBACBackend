from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseModel):
    """Default SQLite database"""

    name: str

    @property
    def url(self) -> str:
        return f"sqlite+aiosqlite:///{self.name}"


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="backend_",
        env_nested_delimiter="__",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    db: DatabaseSettings


config = Config()
