import pytest

from confload.env import get_bool, get_int


@pytest.mark.parametrize("raw", ["true", "TRUE", "1", "yes", "on"])
def test_truthy(raw):
    assert get_bool({"F": raw}, "F") is True


@pytest.mark.parametrize("raw", ["false", "False", "0", "no", "off", ""])
def test_falsy(raw):
    assert get_bool({"F": raw}, "F", default=True) is False


def test_missing_uses_default():
    assert get_bool({}, "F", default=True) is True
    assert get_bool({}, "F") is False


def test_get_int():
    assert get_int({"N": "7"}, "N") == 7
    assert get_int({}, "N", 3) == 3
