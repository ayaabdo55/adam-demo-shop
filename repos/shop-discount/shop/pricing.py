"""Pricing helpers: discount codes and rounding."""
from decimal import Decimal, ROUND_HALF_UP

from .errors import InvalidDiscountError

DISCOUNTS = {
    "SAVE10": Decimal("0.10"),
    "SAVE20": Decimal("0.20"),
}

CENT = Decimal("0.01")


def round_money(value: Decimal) -> Decimal:
    """Round to cents using half-up (see DEMO-87)."""
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def apply_discount(amount: Decimal, code: str) -> Decimal:
    """Return `amount` reduced by the percentage that `code` gives."""
    rate = DISCOUNTS.get(code.upper())
    if rate is None:
        raise InvalidDiscountError(f"Unknown discount code: {code}")
    return round_money(amount - amount * rate)
