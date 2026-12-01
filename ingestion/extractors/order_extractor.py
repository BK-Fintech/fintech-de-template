"""PostgreSQL incremental extractor for public.orders.

TODO (Buổi 4): Kết nối PostgreSQL bằng psycopg, kéo dữ liệu theo cửa sổ --date (updated_at),
giữ nguyên kiểu DECIMAL và múi giờ gốc.
"""

from __future__ import annotations

from datetime import date


def extract_orders(run_date: date, chunk_size: int = 500) -> list[dict]:
    """Extract orders updated on run_date from PostgreSQL."""
    raise NotImplementedError("TODO (Buổi 4): Implement extract_orders()")
