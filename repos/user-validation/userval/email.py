"""Email validation (pragmatic, not full RFC 5322)."""
import re

EMAIL_RE = re.compile(r"^[A-Za-z0-9._-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}$")


def validate_email(address: str) -> bool:
    return bool(EMAIL_RE.match(address.strip()))
