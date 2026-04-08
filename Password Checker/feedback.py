RULE_FEEDBACK = {
    "min_length": "Use at least 8 characters.",
    "uppercase": "Add an uppercase letter.",
    "lowercase": "Add a lowercase letter.",
    "digit": "Include a number.",
    "special_character": "Add a special character.",
    "no_spaces": "Remove spaces.",
}

PENALTY_FEEDBACK = {
    "repeated characters (e.g. aaa)": "Avoid repeating characters.",
    "sequential digits (e.g. 123)": "Avoid sequences like 123.",
    "sequential letters (e.g. abc)": "Avoid sequences like abc.",
    "keyboard pattern (e.g. qwerty)": "Avoid keyboard patterns.",
}

STRENGTH_SUMMARY = {
    "Strong": "Strong password.",
    "Medium": "Can be improved.",
    "Weak": "Weak password.",
}

def generate_feedback(validation_result: dict, score_result: dict) -> dict:
    suggestions = []

    suggestions += [RULE_FEEDBACK[r] for r in validation_result["missing"] if r in RULE_FEEDBACK]
    suggestions += [PENALTY_FEEDBACK[p] for p in score_result["penalties"] if p in PENALTY_FEEDBACK]

    if validation_result["valid"]:
        if score_result["breakdown"]["length"] < 20:
            suggestions.append("Make password longer.")
        if score_result["breakdown"]["uniqueness"] < 20:
            suggestions.append("Improve uniqueness.")

    suggestions = list(dict.fromkeys(suggestions))

    return {
        "summary": STRENGTH_SUMMARY.get(score_result["strength"], ""),
        "suggestions": suggestions,
        "has_issues": len(suggestions) > 0,
    }