"""Session 2 checks: Settings loaded from env, no hardcoded secrets."""

from __future__ import annotations

from ingestion.config import Settings


def test_settings_loads_from_env(monkeypatch) -> None:
    monkeypatch.setenv("POSTGRES_HOST", "localhost")
    monkeypatch.setenv("POSTGRES_PORT", "5432")
    monkeypatch.setenv("POSTGRES_USER", "admin")
    monkeypatch.setenv("POSTGRES_PASSWORD", "admin123")
    monkeypatch.setenv("POSTGRES_DB", "ecommerce")
    monkeypatch.setenv("S3_ENDPOINT_URL", "http://localhost:9000")
    monkeypatch.setenv("S3_ACCESS_KEY", "rustfsadmin")
    monkeypatch.setenv("S3_SECRET_KEY", "rustfsadmin")
    monkeypatch.setenv("S3_BUCKET", "datalake")
    monkeypatch.setenv("PAYMENT_API_URL", "http://localhost:8000")

    cfg = Settings(_env_file=None)
    assert cfg.postgres_host == "localhost"
    assert cfg.postgres_port == 5432
    assert cfg.s3_bucket == "datalake"
    assert cfg.payment_api_url == "http://localhost:8000"
