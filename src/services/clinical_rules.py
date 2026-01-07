from typing import Dict


def evaluate_paracetamol(context: Dict[str, str]) -> Dict:
    """
    Reglas clínicas básicas para paracetamol.
    """

    symptoms = context.get("symptoms", "").lower()
    allergies = context.get("allergies", "").lower()
    history = context.get("history", "").lower()

    # 🔒 Bloqueos clínicos
    if "paracetamol" in allergies:
        return {
            "allowed": False,
            "reason": "Alergia conocida al paracetamol"
        }

    if "hepat" in history:
        return {
            "allowed": False,
            "reason": "Antecedentes de enfermedad hepática"
        }

    # ✅ Indicaciones comunes
    if any(word in symptoms for word in ["dolor", "fiebre", "cefalea"]):
        return {
            "allowed": True,
            "justification": (
                "El paracetamol es un analgésico y antipirético "
                "de primera línea para dolor leve a moderado y fiebre."
            ),
            "dose": (
                "Adultos: 500–1000 mg cada 6–8 horas. "
                "No exceder 4 g al día."
            )
        }

    return {
        "allowed": False,
        "reason": "Los síntomas no justifican el uso de paracetamol"
    }


def evaluate_ibuprofen(context: Dict[str, str]) -> Dict:
    """
    Reglas clínicas básicas para ibuprofeno.
    """

    symptoms = context.get("symptoms", "").lower()
    allergies = context.get("allergies", "").lower()
    history = context.get("history", "").lower()

    # 🔒 Bloqueos clínicos
    if "ibuprofeno" in allergies or "aines" in allergies:
        return {
            "allowed": False,
            "reason": "Alergia a AINEs o ibuprofeno"
        }

    if any(word in history for word in ["gastr", "ulcera", "renal"]):
        return {
            "allowed": False,
            "reason": (
                "Antecedentes gastrointestinales o renales "
                "incompatibles con AINEs"
            )
        }

    # ✅ Indicaciones comunes
    if any(word in symptoms for word in ["dolor", "inflamación", "fiebre"]):
        return {
            "allowed": True,
            "justification": (
                "El ibuprofeno es un AINE eficaz para dolor "
                "con componente inflamatorio y fiebre."
            ),
            "dose": (
                "Adultos: 400–600 mg cada 8 horas. "
                "Tomar con alimentos."
            )
        }

    return {
        "allowed": False,
        "reason": "Los síntomas no justifican el uso de ibuprofeno"
    }
