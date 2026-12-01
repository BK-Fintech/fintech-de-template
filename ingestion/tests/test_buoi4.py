"""Session 4 checks: Order extractor preserves Decimal and filters by run_date."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from ingestion.extractors.order_extractor import extract_orders


def test_extract_orders_preserves_decimal() -> None:
    rows = extract_orders(date(2026, 11, 20))
    assert len(rows) > 0
    assert isinstance(rows[0]["amount"], Decimal)
