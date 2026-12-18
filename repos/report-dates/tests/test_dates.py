from datetime import date

from reports.dates import week_end, week_start


def test_monday_is_its_own_week_start():
    assert week_start(date(2026, 12, 14)) == date(2026, 12, 14)


def test_midweek():
    assert week_start(date(2026, 12, 16)) == date(2026, 12, 14)


def test_sunday_belongs_to_previous_monday():
    assert week_start(date(2026, 12, 20)) == date(2026, 12, 14)


def test_week_end_is_sunday():
    assert week_end(date(2026, 12, 16)) == date(2026, 12, 20)
