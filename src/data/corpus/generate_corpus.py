import json
import uuid
from copy import deepcopy
from base_drugs import BASE_DRUGS

VARIANTS = [
    {"form": "tableta", "strength": "500 mg"},
    {"form": "tableta", "strength": "1 g"},
    {"form": "cápsula", "strength": "400 mg"},
    {"form": "suspensión", "strength": "250 mg/5ml"},
]

def generate_corpus(target_size=1000):
    corpus = []

    while len(corpus) < target_size:
        for drug in BASE_DRUGS:
            for variant in VARIANTS:
                entry = deepcopy(drug)
                entry["drug_id"] = str(uuid.uuid4())
                entry["form"] = variant["form"]
                entry["strength"] = variant["strength"]

                entry["name"] = f"{drug['generic_name']} {variant['strength']}"
                corpus.append(entry)

                if len(corpus) >= target_size:
                    return corpus

    return corpus


if __name__ == "__main__":
    corpus = generate_corpus()
    with open("corpus_1000.json", "w", encoding="utf-8") as f:
        json.dump(corpus, f, indent=2, ensure_ascii=False)

    print(f"Corpus generado: {len(corpus)} medicamentos")
