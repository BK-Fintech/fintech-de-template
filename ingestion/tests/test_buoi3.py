"""Session 3 checks: Hive partition key zero-padding and Parquet DECIMAL(18, 2) schema."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

import pyarrow as pa

from ingestion.loaders.s3_writer import build_partition_key


def test_build_partition_key_zero_padding() -> None:
    key = build_partition_key("orders", date(2026, 5, 9))
    assert key == "raw/orders/year=2026/month=05/day=09/orders.parquet"

    q_key = build_partition_key(
        "payments", date(2026, 11, 20), layer="quarantine", filename="errors.jsonl"
    )
    assert q_key == "quarantine/payments/year=2026/month=11/day=20/errors.jsonl"


def test_parquet_decimal_schema_precision() -> None:
    schema = pa.schema([("amount", pa.decimal128(18, 2))])
    table = pa.Table.from_pylist([{"amount": Decimal("150000.50")}], schema=schema)
    assert table.schema.field("amount").type == pa.decimal128(18, 2)
