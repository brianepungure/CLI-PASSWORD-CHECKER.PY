import string

RULES = {
    "min_length": 8,
    "max_length": 128,
}

def validate_password(password: str) -> dict:
    if not isinstance(password, str):
        raise TypeError("Password must be a string")

    details = {
        "min_length": len(password) >= RULES["min_length"],
        "within_max_length": len(password) <= RULES["max_length"],
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "digit": any(c.isdigit() for c in password),
        "special_character": any(c in string.punctuation for c in password),
        "no_spaces": not any(c.isspace() for c in password),
    }

    missing = [rule for rule, passed in details.items() if not passed]

    return {
        "valid": len(missing) == 0,
        "missing": missing,
        "details": details,
        "length": len(password),
    }