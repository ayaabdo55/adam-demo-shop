# adam-demo-shop

A tiny fake e-commerce backend used as a **demo repository for ADAM**.
It contains one planted bug (see Jira ticket DEMO-101) so ADAM has something real to investigate.

## Layout
- `shop/cart.py`: cart and totals
- `shop/pricing.py`: discount codes, rounding
- `shop/inventory.py`, `shop/orders.py`: stock and order placement
- `tests/`: pytest suite (2 cart tests currently FAIL on purpose)
- `docs/pricing-rules.md`: the intended pricing behaviour

## Run
    pip install -r requirements.txt
    pytest -q
