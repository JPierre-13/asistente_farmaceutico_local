from typing import Dict

from src.services.ollama_client import generate_ai_explanation
from src.services.prompts_loader import load_prompt
from src.services.corpus_loader import load_all_drugs


def justify_recommendation(context: Dict[str, str], drug: str) -> Dict:
    """
    Genera una justificación clínica usando IA
    basada en reglas + corpus farmacológico.
    """

    drugs = load_all_drugs()
    selected = next(
        (d for d in drugs if d["generic_name"].lower() == drug.lower()),
        None
    )

    if not selected:
        return {
            "allowed": False,
            "reason": "Medicamento no encontrado en el corpus."
        }

    prompt_template = load_prompt("clinical_prompt.txt")

    prompt = prompt_template.format(
        symptoms=context.get("symptoms"),
        allergies=context.get("allergies"),
        history=context.get("history"),
        drug=selected["generic_name"],
        indications=", ".join(selected.get("indications", [])),
        contraindications=", ".join(selected.get("contraindications", [])),
        precautions=", ".join(selected.get("precautions", [])),
    )

    explanation = generate_ai_explanation(prompt)

    

    return {
        "allowed": True,
        "drug": selected["generic_name"],
        "justification": explanation,
        "dose": (
            f"{selected['adult_dosage']['dose']} "
            f"{selected['adult_dosage']['frequency']} "
            f"(máx {selected['adult_dosage']['max_daily_dose']})"
        )
    }
