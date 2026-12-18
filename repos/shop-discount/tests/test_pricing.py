from decimal import Decimal

import pytest

from shop.errors import InvalidDiscountError
from shop.pricing import apply_discount, round_money


def test_apply_discount_save10():
    assert apply_discount(Decimal("100.00"), "SAVE10") == Decimal("90.00")


def test_code_is_case_insensitive():
    assert apply_discount(Decimal("50.00"), "save20") == Decimal("40.00")


def test_unknown_code():
    with pytest.raises(InvalidDiscountError):
        apply_discount(Decimal("10"), "NOPE")


def test_half_up_rounding():
    assert round_money(Decimal("2.675")) == Decimal("2.68")
