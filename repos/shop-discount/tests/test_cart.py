from decimal import Decimal

from shop.cart import Cart


def test_total_without_code():
    cart = Cart()
    cart.add_item("A1", Decimal("20.00"), 2)
    assert cart.total == Decimal("40.00")


def test_code_applied_once():
    cart = Cart()
    cart.add_item("A1", Decimal("100.00"))
    cart.apply_code("SAVE10")
    assert cart.total == Decimal("90.00")


def test_discount_not_compounded_when_cart_changes():
    """Regression for DEMO-101: adding an item must not re-apply the code."""
    cart = Cart()
    cart.add_item("A1", Decimal("100.00"))
    cart.apply_code("SAVE10")
    cart.add_item("B2", Decimal("100.00"))
    assert cart.total == Decimal("180.00")  # 200 - 10%


def test_remove_item_keeps_single_discount():
    cart = Cart()
    cart.add_item("A1", Decimal("100.00"))
    cart.add_item("B2", Decimal("100.00"))
    cart.apply_code("SAVE10")
    cart.remove_item("B2")
    assert cart.total == Decimal("90.00")
