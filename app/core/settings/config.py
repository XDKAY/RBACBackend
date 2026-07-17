from pydantic import BaseModel, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseModel):
    """Default SQLite database"""

    name: str

    @property
    def url(self) -> str:
        return f"sqlite+aiosqlite:///{self.name}"


class TokenSettings(BaseModel):
    secret: SecretStr
    algorithm: str
    access_token_exp_minutes: int
    refresh_token_exp_days: int


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="backend_",
        env_nested_delimiter="__",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    db: DatabaseSettings
    token: TokenSettings


config = Config()
