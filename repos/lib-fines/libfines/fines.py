"""Late-fee rules. See docs/fine-rules.md."""
from datetime import date
from decimal import Decimal

DAILY_RATE = Decimal("0.25")
MAX_FINE = Decimal("10.00")
GRACE_DAYS = 2


def days_overdue(due: date, returned: date) -> int:
    return max((returned - due).days, 0)


def calculate_fine(due: date, returned: date) -> Decimal:
    late = days_overdue(due, returned)
    chargeable = late - GRACE_DAYS
    fine = DAILY_RATE * chargeable
    return min(fine, MAX_FINE)
