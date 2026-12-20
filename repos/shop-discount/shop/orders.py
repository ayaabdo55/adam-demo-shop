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
    totals: dict[str, int] = {}
    for item in cart.items:
        totals[item["sku"]] = totals.get(item["sku"], 0) + item["qty"]
    for sku, qty in totals.items():
        inventory.reserve(sku, qty)
    # TODO: send confirmation email (DEMO-110)
    return Order(order_id, list(cart.items), cart.total, cart.discount_code)
