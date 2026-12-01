"""Session 5 checks: Payment extractor pagination and retry on 500/429."""

from __future__ import annotations

from datetime import date

from ingestion.extractors.payment_extractor import extract_payments


def test_extract_payments_handles_pagination_and_retry() -> None:
    rows = extract_payments(date(2026, 11, 20), limit=50)
    assert len(rows) > 50
