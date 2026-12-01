"""Structured logging configuration using loguru."""

from __future__ import annotations

import sys

from loguru import logger

logger.remove()
logger.add(
    sys.stdout,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {module}:{function}:{line} | {message}",
    level="INFO",
)

__all__ = ["logger"]
