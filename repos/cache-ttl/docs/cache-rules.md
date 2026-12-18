# Cache rules

- An entry is **expired exactly at** `set_time + ttl` (at that moment `get` returns the default).
- `len(cache)` counts only live entries.
- Setting an existing key refreshes its TTL.
