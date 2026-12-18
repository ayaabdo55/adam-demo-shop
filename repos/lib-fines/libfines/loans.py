from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal

from .fines import calculate_fine

LOAN_DAYS = 14


@dataclass
class Loan:
    book_id: str
    member_id: str
    checked_out: date

    @property
    def due(self) -> date:
        return self.checked_out + timedelta(days=LOAN_DAYS)

    def fine_on(self, returned: date) -> Decimal:
        return calculate_fine(self.due, returned)
