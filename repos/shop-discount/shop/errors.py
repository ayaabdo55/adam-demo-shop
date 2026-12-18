class ShopError(Exception):
    """Base error for the shop package."""


class InvalidDiscountError(ShopError):
    """Raised when a discount code does not exist."""


class OutOfStockError(ShopError):
    """Raised when an item cannot be reserved."""
