import pytest

from userval.email import validate_email


@pytest.mark.parametrize("addr", ["ann@example.com", "a.b-c_d@site.io", "  bob@example.org  "])
def test_plain_addresses_ok(addr):
    assert validate_email(addr)


@pytest.mark.parametrize("addr", ["ann+news@example.com", "ann+tag@gmail.com"])
def test_plus_tags_ok(addr):
    assert validate_email(addr)


@pytest.mark.parametrize("addr", ["ann@mail.example.com", "ann@dept.uni.ac.uk"])
def test_subdomains_ok(addr):
    assert validate_email(addr)


@pytest.mark.parametrize("addr", ["", "ann", "ann@", "@example.com", "ann@example", "ann@@example.com"])
def test_invalid(addr):
    assert not validate_email(addr)
