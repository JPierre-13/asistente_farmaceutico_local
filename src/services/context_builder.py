def normalize_symptoms(text: str) -> List[str]:
    """
    Normaliza síntomas a conceptos clínicos básicos.
    """
    text = text.lower()

    mapping = {
        "dolor de cabeza": ["cefalea", "dolor"],
        "fiebre": ["fiebre", "temperatura"],
        "inflamación": ["inflamación", "hinchazón"],
        "ardor": ["ardor", "quemazón"]
    }

    normalized = set()
    for key, values in mapping.items():
        if key in text:
            normalized.update(values)

    if not normalized:
        normalized.update(text.split())

    return list(normalized)
