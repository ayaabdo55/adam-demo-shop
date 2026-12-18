# Pricing rules

- Discount codes are percentage-based and defined in `shop/pricing.py` (`DISCOUNTS`).
- A discount applies **once**, to the cart **subtotal** (sum of item price x qty).
- Money is rounded half-up to cents (`round_money`).
- Changing the cart (add/remove item, apply code) must recompute the total from the subtotal.
