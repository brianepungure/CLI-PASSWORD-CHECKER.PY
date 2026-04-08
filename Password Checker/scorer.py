
import string

WEIGHTS = {
    "length": 30,
    "variety": 40,
    "uniqueness": 30,
}

def score_password(password: str, validation_result: dict) -> dict:
    length_score = _score_length(password)
    variety_score = _score_variety(password)
    uniqueness_score, penalties = _score_uniqueness(password)

    total_score = length_score + variety_score + uniqueness_score
    strength = _get_strength(total_score)

    return {
        "score": total_score,
        "strength": strength,
        "breakdown": {
            "length": length_score,
            "variety": variety_score,
            "uniqueness": uniqueness_score,
        },
        "penalties": penalties,
    }

def _score_length(password: str) -> int:
    length = len(password)

    if length >= 16:
        return WEIGHTS["length"]
    elif length >= 12:
        return int(WEIGHTS["length"] * 0.8)
    elif length >= 8:
        return int(WEIGHTS["length"] * 0.6)
    else:
        return int(WEIGHTS["length"] * 0.3)

def _score_variety(password: str) -> int:
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    types_used = sum([has_upper, has_lower, has_digit, has_special])
    return int((types_used / 4) * WEIGHTS["variety"])

def _score_uniqueness(password: str) -> tuple:
    penalties = []
    score = WEIGHTS["uniqueness"]

    if _has_repeated_chars(password):
        penalties.append("repeated characters (e.g. aaa)")
        score -= 10

    if _has_sequential_digits(password):
        penalties.append("sequential digits (e.g. 123)")
        score -= 10

    if _has_sequential_letters(password):
        penalties.append("sequential letters (e.g. abc)")
        score -= 10

    if _has_keyboard_pattern(password):
        penalties.append("keyboard pattern (e.g. qwerty)")
        score -= 10

    return max(score, 0), penalties

def _has_repeated_chars(password: str) -> bool:
    count = 1
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            count += 1
            if count >= 3:
                return True
        else:
            count = 1
    return False

def _has_sequential_digits(password: str) -> bool:
    seq = "0123456789"
    rev = seq[::-1]
    return any(s in password for s in [seq[i:i+3] for i in range(8)] + [rev[i:i+3] for i in range(8)])

def _has_sequential_letters(password: str) -> bool:
    alpha = "abcdefghijklmnopqrstuvwxyz"
    rev = alpha[::-1]
    pwd = password.lower()
    return any(s in pwd for s in [alpha[i:i+3] for i in range(24)] + [rev[i:i+3] for i in range(24)])

def _has_keyboard_pattern(password: str) -> bool:
    patterns = ["qwerty", "asdf", "zxcv", "1234", "abcd"]
    pwd = password.lower()
    return any(p in pwd for p in patterns)

def _get_strength(score: int) -> str:
    if score >= 80:
        return "Strong"
    elif score >= 50:
        return "Medium"
    return "Weak"