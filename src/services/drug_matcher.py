from typing import List, Dict


def normalize(text: str) -> str:
    return text.lower().strip()


def match_drugs_by_symptoms(
    drugs: List[Dict],
    symptoms_text: str
) -> List[Dict]:
    """
    Filtra medicamentos cuyo campo 'indications'
    coincide con los síntomas descritos.
    """

    if not symptoms_text:
        return []

    symptoms = normalize(symptoms_text)

    matched = []

    for drug in drugs:
        indications = drug.get("indications", [])
        indications_text = " ".join(indications).lower()

        if any(symptom in indications_text for symptom in symptoms.split()):
            matched.append(drug)

    return matched
