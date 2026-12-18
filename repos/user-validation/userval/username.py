import re

USERNAME_RE = re.compile(r"^[a-z][a-z0-9_]{2,19}$")


def validate_username(name: str) -> bool:
    return bool(USERNAME_RE.match(name))
