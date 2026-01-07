from typing import Dict, Tuple


def is_drug_allowed(context: Dict[str, str], drug: str) -> Tuple[bool, str]:
    """
    Evalúa reglas farmacológicas duras.
    Retorna:
    - (True, "") si está permitido
    - (False, motivo) si está bloqueado
    """

    symptoms = (context.get("symptoms") or "").lower()
    allergies = (context.get("allergies") or "").lower()
    history = (context.get("history") or "").lower()

    drug = drug.lower()

    # =========================
    # BLOQUEOS POR ALERGIAS
    # =========================

    if drug == "ibuprofeno":
        if "aine" in allergies or "ibuprofeno" in allergies:
            return False, "Alergia conocida a antiinflamatorios no esteroideos (AINEs)."

    if drug == "paracetamol":
        if "paracetamol" in allergies:
            return False, "Alergia conocida al paracetamol."

    # =========================
    # BLOQUEOS POR ANTECEDENTES
    # =========================

    if drug == "ibuprofeno":
        if any(term in history for term in [
            "gastritis",
            "ulcera",
            "úlcera",
            "insuficiencia renal",
            "riñón",
            "renal"
        ]):
            return False, (
                "Antecedentes que aumentan el riesgo gastrointestinal "
                "o renal con ibuprofeno."
            )

    if drug == "paracetamol":
        if any(term in history for term in [
            "hígado",
            "hepatitis",
            "cirrosis",
            "insuficiencia hepática"
        ]):
            return False, (
                "Antecedentes hepáticos que contraindican el uso de paracetamol."
            )

    # =========================
    # BLOQUEOS POR SÍNTOMAS
    # =========================

    if drug == "ibuprofeno":
        if "embarazo" in history:
            return False, "El ibuprofeno no se recomienda durante el embarazo."

    # =========================
    # SI PASA TODAS LAS REGLAS
    # =========================

    return True, ""
