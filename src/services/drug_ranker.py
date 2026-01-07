from typing import Dict, List


def rank_drugs(
    drugs: List[Dict],
    context: Dict[str, str]
) -> List[Dict]:
    """
    Asigna una puntuación clínica a cada medicamento
    según alergias y antecedentes.
    """

    allergies = context.get("allergies", "").lower()
    history = context.get("history", "").lower()

    ranked = []

    for drug in drugs:
        score = 100  # puntuación base
        reasons = []

        # ❌ Contraindicaciones duras
        for contraindication in drug.get("contraindications", []):
            if contraindication.lower() in allergies or contraindication.lower() in history:
                score = 0
                reasons.append(f"Contraindicado: {contraindication}")
                break

        # ⚠️ Precauciones
        for precaution in drug.get("precautions", []):
            if precaution.lower() in history:
                score -= 30
                reasons.append(f"Precaución: {precaution}")

        ranked.append({
            "drug": drug,
            "score": score,
            "reasons": reasons
        })

    # Ordenar por score descendente
    ranked.sort(key=lambda x: x["score"], reverse=True)

    return ranked