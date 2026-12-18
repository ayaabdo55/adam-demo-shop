def password_strength(pw: str) -> str:
    score = sum([len(pw) >= 10, any(c.isdigit() for c in pw), any(c.isupper() for c in pw)])
    return ["weak", "weak", "ok", "strong"][score]
