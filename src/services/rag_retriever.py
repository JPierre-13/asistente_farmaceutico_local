from typing import Dict, List

from src.services.corpus_loader import load_all_drugs
from src.services.drug_matcher import match_drugs_by_symptoms


def retrieve_relevant_drugs(context: Dict[str, str]) -> List[Dict]:
    """
    Recupera medicamentos relevantes desde el corpus
    según los síntomas del usuario.
    """

    symptoms = context.get("symptoms", "")

    drugs = load_all_drugs()

    matched_drugs = match_drugs_by_symptoms(
        drugs=drugs,
        symptoms_text=symptoms
    )

    return matched_drugs
