from collections import defaultdict
from datetime import date

from .dates import week_start


def totals_by_week(rows: list[tuple[date, int]]) -> dict[date, int]:
    out: dict[date, int] = defaultdict(int)
    for day, amount in rows:
        out[week_start(day)] += amount
    return dict(out)
