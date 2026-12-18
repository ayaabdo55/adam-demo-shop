from todoapi.store import TodoStore


def test_store_first_page_has_first_items():
    s = TodoStore()
    for i in range(12):
        s.add(f"t{i}")
    assert [t.title for t in s.list(1, 5)] == ["t0", "t1", "t2", "t3", "t4"]
    assert s.pages(5) == 3
