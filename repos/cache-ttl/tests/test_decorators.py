from ttlcache.decorators import cached


def test_cached_calls_once():
    calls = []

    @cached(60)
    def f(x):
        calls.append(x)
        return x * 2

    assert f(2) == 4 and f(2) == 4
    assert calls == [2]
