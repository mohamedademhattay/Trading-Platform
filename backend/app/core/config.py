from typing import List

from pydantic import AnyHttpUrl, BaseSettings, PostgresDsn, validator


class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "trading-platform"
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = ["http://localhost:4200"]
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_SERVER: str = "db"
    POSTGRES_DB: str = "trading"
    SQLALCHEMY_DATABASE_URI: str = "postgresql+asyncpg://postgres:postgres@db/trading"
    REDIS_URL: str = "redis://redis:6379/0"

    @validator("SQLALCHEMY_DATABASE_URI", pre=True)
    def assemble_db_connection(cls, value: str, values: dict) -> str:
        if value:
            return value
        return PostgresDsn.build(
            scheme="postgresql+asyncpg",
            user=values.get("POSTGRES_USER"),
            password=values.get("POSTGRES_PASSWORD"),
            host=values.get("POSTGRES_SERVER"),
            path=f"/{values.get('POSTGRES_DB') or ''}",
        )


settings = Settings()
