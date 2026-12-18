import functools

from .cache import TTLCache


def cached(ttl: float):
    def wrap(fn):
        cache = TTLCache(ttl)

        @functools.wraps(fn)
        def inner(*args):
            key = repr(args)
            hit = cache.get(key)
            if hit is not None:
                return hit
            value = fn(*args)
            cache.set(key, value)
            return value

        return inner

    return wrap
