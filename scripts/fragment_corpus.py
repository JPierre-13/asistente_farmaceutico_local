import json
from pathlib import Path

CORPUS_FILE = Path("src/data/corpus/corpus_1000.json")
OUTPUT_FILE = Path("src/data/corpus/fragments.json")


def fragment_corpus():
    if not CORPUS_FILE.exists():
        raise FileNotFoundError("❌ No existe corpus_1000.json")

    with open(CORPUS_FILE, "r", encoding="utf-8") as f:
        drugs = json.load(f)

    fragments = []

    for drug in drugs:
        text = (
            f"{drug['generic_name'].capitalize()} es un medicamento del grupo "
            f"{drug['category']}. Está indicado para "
            f"{', '.join(drug['indications'])}. "
            f"Está contraindicado en {', '.join(drug['contraindications'])}. "
            f"Se recomienda precaución en {', '.join(drug['precautions'])}. "
            f"Dosis habitual en adultos: {drug['adult_dosage']}."
        )

        fragment = {
            "fragment_id": drug["drug_id"],
            "drug_name": drug["generic_name"],
            "category": drug["category"],
            "text": text
        }

        fragments.append(fragment)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(fragments, f, indent=2, ensure_ascii=False)

    print(f"✅ Fragmentación completada")
    print(f"📄 Fragmentos generados: {len(fragments)}")
    print(f"📁 Archivo: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    fragment_corpus()
