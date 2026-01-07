import requests
from typing import List

OLLAMA_EMBED_URL = "http://localhost:11434/api/embeddings"
MODEL_NAME = "nomic-embed-text"


def get_embedding(text: str) -> List[float]:
    response = requests.post(
        OLLAMA_EMBED_URL,
        json={
            "model": MODEL_NAME,
            "prompt": text
        },
        timeout=60
    )

    response.raise_for_status()
    data = response.json()
    return data["embedding"]
