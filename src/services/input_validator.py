import re
from typing import Optional


NEGATIVE_RESPONSES = {
    "no", "ninguna", "ninguno", "ningún", "ningun",
    "no tengo", "no presento", "ninguna alergia"
}


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower().strip())


def is_empty_or_irrelevant(text: Optional[str]) -> bool:
    if not text:
        return True

    text = normalize(text)

    if len(text) < 3:
        return True

    if text in {"ok", "vale", "bien", "hola", "gracias"}:
        return True

    return False


def is_negative(text: str) -> bool:
    text = normalize(text)
    return any(text.startswith(n) for n in NEGATIVE_RESPONSES)
