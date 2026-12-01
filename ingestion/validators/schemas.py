"""Pydantic validation schemas for orders and payments.

TODO (Buổi 6): Định nghĩa OrderRecord, PaymentRecord (amount: Decimal > 0, currency hợp lệ)
và hàm validate_records() tách luồng valid / quarantine.
"""

from __future__ import annotations

from typing import TypeVar

from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


class OrderRecord(BaseModel):
    """Schema for a valid order record at Bronze ingestion."""

    # TODO (Buổi 6): Khai báo các trường của OrderRecord


class PaymentRecord(BaseModel):
    """Schema for a valid payment record at Bronze ingestion."""

    # TODO (Buổi 6): Khai báo các trường của PaymentRecord


def validate_records(raw_records: list[dict], model_cls: type[T]) -> tuple[list[dict], list[dict]]:
    """Validate raw records against model_cls.

    Returns (valid_records, quarantine_records) where each quarantine item contains
    both the raw_record and error_reason.
    """
    raise NotImplementedError("TODO (Buổi 6): Implement validate_records()")
