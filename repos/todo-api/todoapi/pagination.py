"""Pagination helpers. Pages are 1-based (see docs/api-rules.md)."""
import math


def paginate(items: list, page: int, per_page: int = 10) -> list:
    if page < 1 or per_page < 1:
        raise ValueError("page and per_page must be >= 1")
    start = page * per_page
    end = start + per_page
    return items[start:end]


def total_pages(count: int, per_page: int = 10) -> int:
    return math.ceil(count / per_page) if count else 0
