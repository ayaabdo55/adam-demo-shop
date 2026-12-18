from libfines.members import Member


def test_can_borrow():
    assert Member("m1", "Ann").can_borrow()


def test_limit():
    assert not Member("m1", "Ann", max_loans=1, active_loans=1).can_borrow()
