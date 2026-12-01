"""Session 6 checks: Pydantic validation splits valid vs quarantine records."""

from __future__ import annotations

from ingestion.validators.schemas import PaymentRecord, validate_records


def test_validate_records_splits_invalid_to_quarantine() -> None:
    sample = [
        {
            "txn_id": "TXN-1",
            "order_id": "ORD-1",
            "amount": "150000.00",
            "currency": "VND",
            "payment_method": "MOMO",
            "status": "SUCCESS",
            "paid_at": "2026-11-20T14:35:10+07:00",
        },
        {
            "txn_id": "TXN-2",
            "order_id": "",
            "amount": "-50000.00",
            "currency": "VND",
            "payment_method": "MOMO",
            "status": "SUCCESS",
            "paid_at": "2026-11-20T14:35:10+07:00",
        },
    ]
    valid, quarantine = validate_records(sample, PaymentRecord)
    assert len(valid) == 1
    assert len(quarantine) == 1
    assert "error_reason" in quarantine[0]
