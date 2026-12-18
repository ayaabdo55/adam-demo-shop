from decimal import Decimal

import pytest

from shop.cart import Cart
from shop.errors import OutOfStockError
from shop.inventory import Inventory
from shop.orders import place_order


def test_place_order_reserves_stock():
    inv = Inventory({"A1": 5})
    cart = Cart()
    cart.add_item("A1", Decimal("10.00"), 2)
    order = place_order("o-1", cart, inv)
    assert order.total == Decimal("20.00")
    assert inv.available("A1") == 3


def test_out_of_stock():
    inv = Inventory({"A1": 1})
    cart = Cart()
    cart.add_item("A1", Decimal("10.00"), 2)
    with pytest.raises(OutOfStockError):
        place_order("o-2", cart, inv)
