"""Parquet and JSONL writer for RustFS (S3-compatible Object Storage).

TODO (Buổi 3): Hoàn thiện build_partition_key(), write_parquet(), write_jsonl().
"""

from __future__ import annotations

from datetime import date

import pyarrow as pa


def build_partition_key(
    source: str,
    run_date: date,
    layer: str = "raw",
    filename: str | None = None,
) -> str:
    """Build Hive-style S3 partition key.

    Example: raw/orders/year=2026/month=11/day=20/orders.parquet
    """
    raise NotImplementedError("TODO (Buổi 3): Implement build_partition_key()")


def write_parquet(records: list[dict], schema: pa.Schema, s3_key: str) -> int:
    """Write records as Snappy-compressed Parquet to RustFS and return byte size."""
    raise NotImplementedError("TODO (Buổi 3): Implement write_parquet()")


def write_jsonl(records: list[dict], s3_key: str) -> int:
    """Write quarantine records as JSONL to RustFS and return byte size."""
    raise NotImplementedError("TODO (Buổi 3): Implement write_jsonl()")
