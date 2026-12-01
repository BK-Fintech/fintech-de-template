"""Environment verification script for Session 1.

Checks connectivity to PostgreSQL, RustFS (S3 API), and Mock Payment Gateway API.
"""

from __future__ import annotations

import os
import sys

import boto3
import httpx
import psycopg
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError
from dotenv import load_dotenv


def main() -> int:
    load_dotenv()
    ok = True

    # 1. PostgreSQL
    try:
        conninfo = (
            f"host={os.getenv('POSTGRES_HOST', 'localhost')} "
            f"port={os.getenv('POSTGRES_PORT', '5432')} "
            f"user={os.getenv('POSTGRES_USER', 'admin')} "
            f"password={os.getenv('POSTGRES_PASSWORD', 'admin123')} "
            f"dbname={os.getenv('POSTGRES_DB', 'ecommerce')}"
        )
        with psycopg.connect(conninfo, connect_timeout=5) as conn, conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM public.orders;")
            row = cur.fetchone()
            count = row[0] if row else 0
        print(f"[OK] PostgreSQL: connected (public.orders has {count} rows)")
    except psycopg.Error as exc:
        print(f"[FAIL] PostgreSQL: {exc}")
        ok = False

    # 2. RustFS (S3)
    try:
        bucket = os.getenv("S3_BUCKET", "datalake")
        s3 = boto3.client(
            "s3",
            endpoint_url=os.getenv("S3_ENDPOINT_URL", "http://localhost:9000"),
            aws_access_key_id=os.getenv("S3_ACCESS_KEY", "rustfsadmin"),
            aws_secret_access_key=os.getenv("S3_SECRET_KEY", "rustfsadmin"),
            config=Config(s3={"addressing_style": "path"}),
        )
        buckets = [b["Name"] for b in s3.list_buckets().get("Buckets", [])]
        if bucket in buckets:
            print(f"[OK] RustFS: connected (bucket '{bucket}' exists)")
        else:
            print(
                f"[WARN] RustFS: connected, but bucket '{bucket}' not found (available: {buckets})"
            )
    except (BotoCoreError, ClientError) as exc:
        print(f"[FAIL] RustFS: {exc}")
        ok = False

    # 3. Mock Payment API
    try:
        api_url = os.getenv("PAYMENT_API_URL", "http://localhost:8000").rstrip("/")
        resp = httpx.get(f"{api_url}/health", timeout=5.0)
        resp.raise_for_status()
        print(f"[OK] Mock Payment API: {resp.json()}")
    except httpx.HTTPError as exc:
        print(f"[FAIL] Mock Payment API: {exc}")
        ok = False

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
