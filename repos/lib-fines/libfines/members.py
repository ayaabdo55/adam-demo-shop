from dataclasses import dataclass


@dataclass
class Member:
    member_id: str
    name: str
    max_loans: int = 5
    active_loans: int = 0

    def can_borrow(self) -> bool:
        return self.active_loans < self.max_loans
