"""Date helpers. Weeks start on MONDAY (see docs/report-rules.md)."""
from datetime import date, timedelta


def week_start(d: date) -> date:
    return d - timedelta(days=d.weekday() + 1)


def week_end(d: date) -> date:
    return week_start(d) + timedelta(days=6)
