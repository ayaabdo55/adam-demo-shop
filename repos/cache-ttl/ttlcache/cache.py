"""TTL cache. An entry is expired from exactly `ttl` seconds after it was set."""
import time
from typing import Any, Callable


class TTLCache:
    def __init__(self, ttl: float, clock: Callable[[], float] = time.monotonic) -> None:
        self.ttl = ttl
        self.clock = clock
        self._data: dict[str, tuple[Any, float]] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = (value, self.clock() + self.ttl)

    def get(self, key: str, default: Any = None) -> Any:
        item = self._data.get(key)
        if item is None:
            return default
        value, expires = item
        if self.clock() > expires:
            del self._data[key]
            return default
        return value

    def __len__(self) -> int:
        return len(self._data)
