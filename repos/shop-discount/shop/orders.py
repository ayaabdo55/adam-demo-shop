"""Turns a cart into an order."""
from dataclasses import dataclass
from decimal import Decimal

from .cart import Cart
from .inventory import Inventory


@dataclass
class Order:
    order_id: str
    items: list[dict]
    total: Decimal
    discount_code: str | None


def place_order(order_id: str, cart: Cart, inventory: Inventory) -> Order:
    for item in cart.items:
        inventory.reserve(item["sku"], item["qty"])
    # TODO: send confirmation email (DEMO-110)
    return Order(order_id, list(cart.items), cart.total, cart.discount_code)
