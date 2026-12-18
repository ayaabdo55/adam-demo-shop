"""Very small in-memory inventory."""
from .errors import OutOfStockError


class Inventory:
    def __init__(self, stock: dict[str, int] | None = None) -> None:
        self._stock = dict(stock or {})

    def available(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def reserve(self, sku: str, qty: int) -> None:
        if self.available(sku) < qty:
            raise OutOfStockError(f"{sku}: only {self.available(sku)} left")
        self._stock[sku] -= qty
