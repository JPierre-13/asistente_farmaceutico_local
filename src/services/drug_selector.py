from typing import Dict, Any, List
from collections import defaultdict

from src.services.semantic_search import search_relevant_fragments
from src.services.rules_engine import is_drug_allowed
from src.services.clinical_justifier import justify_recommendation


def select_best_drug(context: Dict[str, str]) -> Dict[str, Any]:
    """
    Selecciona el mejor medicamento usando:
    - Búsqueda semántica (RAG)
    - Ranking clínico
    - Reglas de seguridad
    """

    symptoms = context.get("symptoms", "")
    if not symptoms:
        return {
            "allowed": False,
            "reason": "No se proporcionaron síntomas clínicos."
        }

    # 1️⃣ Búsqueda semántica de fragmentos
    fragments = search_relevant_fragments(symptoms, top_k=10)

    if not fragments:
        return {
            "allowed": False,
            "reason": "No se encontraron opciones terapéuticas relevantes."
        }

    # 2️⃣ Ranking por medicamento
    drug_scores = defaultdict(int)
    drug_metadata = {}

    for frag in fragments:
        drug = frag.get("drug")
        if not drug:
            continue

        drug_scores[drug] += frag.get("weight", 1)
        drug_metadata[drug] = frag

    # 3️⃣ Ordenar por score
    ranked_drugs = sorted(
        drug_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    # 4️⃣ Evaluar uno por uno con reglas clínicas
    for drug, score in ranked_drugs:

        allowed, reason = is_drug_allowed(context, drug)
        if not allowed:
            continue

        # 5️⃣ Justificación clínica (IA + reglas)
        result = justify_recommendation(context=context, drug=drug)

        if not result.get("allowed"):
            continue

        # 6️⃣ Respuesta final
        return {
            "allowed": True,
            "drug": drug,
            "justification": result.get("justification"),
            "dose": result.get("dose"),
            "model": "rules + RAG + ollama",
            "rules": "clinical_safety",
            "score": score
        }

    return {
        "allowed": False,
        "reason": "No se encontró un medicamento seguro según los criterios clínicos."
    }
