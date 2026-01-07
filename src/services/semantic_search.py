import numpy as np
from sentence_transformers import SentenceTransformer

from src.services.embedding_store import EmbeddingStore

model = SentenceTransformer("all-MiniLM-L6-v2")


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def search_relevant_fragments(query: str, top_k: int = 5):
    store = EmbeddingStore.load()
    embeddings = store["embeddings"]
    metadata = store["metadata"]

    query_embedding = model.encode(query)

    scores = []
    for i, emb in enumerate(embeddings):
        score = cosine_similarity(query_embedding, emb)
        scores.append((score, metadata[i]))

    scores.sort(reverse=True, key=lambda x: x[0])

    results = []
    for score, drug in scores[:top_k]:
        results.append({
            "drug": drug["generic_name"],
            "weight": round(score, 3),
            "data": drug
        })

    return results
