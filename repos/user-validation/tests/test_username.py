from userval.username import validate_username


def test_username():
    assert validate_username("ann_01")
    assert not validate_username("1ann")
    assert not validate_username("a")
