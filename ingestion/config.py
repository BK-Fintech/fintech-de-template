"""Application settings loaded from environment variables (.env).

TODO (Buổi 2): Hoàn thiện các field cấu hình bằng pydantic-settings.
"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuration for PostgreSQL, RustFS (S3), and Mock Payment API."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # TODO (Buổi 2): Khai báo các thuộc tính:
    # postgres_host: str
    # postgres_port: int
    # postgres_user: str
    # postgres_password: str
    # postgres_db: str
    # s3_endpoint_url: str
    # s3_access_key: str
    # s3_secret_key: str
    # s3_bucket: str
    # payment_api_url: str


settings = Settings()
