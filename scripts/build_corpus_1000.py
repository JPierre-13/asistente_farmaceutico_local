import json
from pathlib import Path

OUTPUT_DIR = Path("src/data/corpus")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "corpus_1000.json"


BASE_DRUGS = [
    {
        "generic_name": "paracetamol",
        "category": "analgésico",
        "indications": ["dolor", "fiebre"],
        "contraindications": ["insuficiencia hepática grave"],
        "precautions": ["embarazo"],
        "interactions": ["alcohol"],
        "adult_dosage": "500–1000 mg cada 6–8 horas (máx 4 g/día)"
    },
    {
        "generic_name": "ibuprofeno",
        "category": "AINE",
        "indications": ["dolor", "inflamación", "fiebre"],
        "contraindications": ["úlcera gástrica", "insuficiencia renal"],
        "precautions": ["hipertensión", "embarazo"],
        "interactions": ["anticoagulantes"],
        "adult_dosage": "400–600 mg cada 8 horas (máx 2.4 g/día)"
    },
    {
        "generic_name": "omeprazol",
        "category": "gastroprotector",
        "indications": ["acidez", "reflujo", "gastritis"],
        "contraindications": ["hipersensibilidad"],
        "precautions": ["uso prolongado"],
        "interactions": ["clopidogrel"],
        "adult_dosage": "20–40 mg una vez al día"
    },
    {
        "generic_name": "loratadina",
        "category": "antihistamínico",
        "indications": ["alergia", "rinitis", "urticaria"],
        "contraindications": ["hipersensibilidad"],
        "precautions": ["insuficiencia hepática"],
        "interactions": [],
        "adult_dosage": "10 mg una vez al día"
    },
    {
        "generic_name": "azitromicina",
        "category": "antibiótico",
        "indications": ["infección respiratoria", "faringitis"],
        "contraindications": ["arritmias"],
        "precautions": ["enfermedad hepática"],
        "interactions": ["antiarrítmicos"],
        "adult_dosage": "500 mg/día por 3 días"
    },
]


def build_corpus_1000():
    drugs = []
    counter = 1

    while len(drugs) < 1000:
        for base in BASE_DRUGS:
            if len(drugs) >= 1000:
                break

            drug = {
                "drug_id": f"DRUG{counter:04}",
                **base
            }

            drugs.append(drug)
            counter += 1

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(drugs, f, indent=2, ensure_ascii=False)

    print(f"✅ Corpus generado correctamente")
    print(f"📦 Total medicamentos: {len(drugs)}")
    print(f"📁 Archivo: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    build_corpus_1000()
