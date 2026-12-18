from ttlcache.cache import TTLCache


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


def make(ttl=10):
    clock = Clock()
    return TTLCache(ttl, clock), clock


def test_hit_before_expiry():
    c, clock = make()
    c.set("a", 1)
    clock.now = 9.9
    assert c.get("a") == 1


def test_expired_exactly_at_ttl():
    c, clock = make()
    c.set("a", 1)
    clock.now = 10
    assert c.get("a") is None


def test_len_ignores_expired_entries():
    c, clock = make()
    c.set("a", 1)
    c.set("b", 2)
    clock.now = 11
    assert len(c) == 0


def test_overwrite_refreshes_ttl():
    c, clock = make()
    c.set("a", 1)
    clock.now = 8
    c.set("a", 2)
    clock.now = 15
    assert c.get("a") == 2
