"""REST API extractor for Mock Payment Gateway.

TODO: Gọi GET /api/v1/payments có phân trang (pagination) và retry với tenacity
cho các lỗi tạm thời (429, 500, 502, 503), dừng ngay với lỗi vĩnh viễn (400, 401, 404).
"""

from __future__ import annotations

from datetime import date


def extract_payments(run_date: date, limit: int = 50) -> list[dict]:
    """Extract all payment pages for run_date from Mock Payment API."""
    raise NotImplementedError("TODO: Implement extract_payments()")
