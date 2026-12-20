"""Shopping cart with optional discount code."""
from decimal import Decimal
from typing import Optional

from .pricing import apply_discount, round_money


class Cart:
    def __init__(self) -> None:
        self.items: list[dict] = []
        self.discount_code: Optional[str] = None
        self.total = Decimal("0.00")

    def subtotal(self) -> Decimal:
        return round_money(sum((i["price"] * i["qty"] for i in self.items), Decimal("0")))

    def add_item(self, sku: str, price: Decimal, qty: int = 1) -> None:
        for item in self.items:
            if item["sku"] == sku:
                item["qty"] += qty
                self.recalculate()
                return
        self.items.append({"sku": sku, "price": Decimal(price), "qty": qty})
        self.recalculate()

    def remove_item(self, sku: str) -> None:
        self.items = [i for i in self.items if i["sku"] != sku]
        self.recalculate()

    def apply_code(self, code: str) -> None:
        self.discount_code = code.upper()
        self.recalculate()

    def recalculate(self) -> None:
        # Recompute the cart total after any change.
        base = self.total if self.discount_code else self.subtotal()
        if self.discount_code:
            self.total = apply_discount(base, self.discount_code)
        else:
            self.total = base
