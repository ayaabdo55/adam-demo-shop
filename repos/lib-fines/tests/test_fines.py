from datetime import date
from decimal import Decimal

from libfines.fines import calculate_fine, days_overdue

DUE = date(2026, 12, 1)


def test_days_overdue_never_negative():
    assert days_overdue(DUE, date(2026, 11, 28)) == 0


def test_on_time_is_free():
    assert calculate_fine(DUE, date(2026, 12, 1)) == Decimal("0")


def test_early_return_is_free():
    assert calculate_fine(DUE, date(2026, 11, 25)) == Decimal("0")


def test_within_grace_is_free():
    assert calculate_fine(DUE, date(2026, 12, 3)) == Decimal("0")


def test_four_days_late():
    assert calculate_fine(DUE, date(2026, 12, 5)) == Decimal("0.50")


def test_fine_is_capped():
    assert calculate_fine(DUE, date(2027, 3, 1)) == Decimal("10.00")
