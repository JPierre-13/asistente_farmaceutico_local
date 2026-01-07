import json
import pickle
from pathlib import Path
from sentence_transformers import SentenceTransformer

# 📁 Archivos
CORPUS_FILE = Path("src/data/corpus/corpus_1000.json")
OUTPUT_FILE = Path("src/data/corpus/embeddings.pkl")

# 🧠 Modelo de embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")


def build_embeddings():
    if not CORPUS_FILE.exists():
        raise FileNotFoundError(f"No se encontró el corpus: {CORPUS_FILE}")

    with open(CORPUS_FILE, encoding="utf-8") as f:
        drugs = json.load(f)

    texts = []
    metadata = []

    for drug in drugs:
        text = (
            f"{drug.get('generic_name', '')} "
            f"{' '.join(drug.get('indications', []))} "
            f"{drug.get('category', '')}"
        )

        texts.append(text)
        metadata.append(drug)

    embeddings = model.encode(texts, show_progress_bar=True)

    with open(OUTPUT_FILE, "wb") as f:
        pickle.dump(
            {
                "embeddings": embeddings,
                "metadata": metadata,
            },
            f,
        )

    print(f"✅ Embeddings generados correctamente: {len(embeddings)}")
    print(f"📁 Archivo: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    build_embeddings()
