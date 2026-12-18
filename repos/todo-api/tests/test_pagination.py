import pytest

from todoapi.pagination import paginate, total_pages

ITEMS = list(range(25))


def test_first_page():
    assert paginate(ITEMS, 1) == ITEMS[0:10]


def test_last_partial_page():
    assert paginate(ITEMS, 3) == ITEMS[20:25]


def test_beyond_last_page_is_empty():
    assert paginate(ITEMS, 4) == []


def test_total_pages():
    assert total_pages(25) == 3 and total_pages(0) == 0


def test_invalid_page():
    with pytest.raises(ValueError):
        paginate(ITEMS, 0)
