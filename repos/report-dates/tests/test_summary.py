from datetime import date

from reports.format import money
from reports.summary import totals_by_week


def test_same_week_is_summed():
    rows = [(date(2026, 12, 14), 100), (date(2026, 12, 16), 50)]
    assert totals_by_week(rows) == {date(2026, 12, 14): 150}


def test_money():
    assert money(123456) == "1,234.56"
