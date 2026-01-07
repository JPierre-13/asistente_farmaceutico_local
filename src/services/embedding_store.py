import pickle
from pathlib import Path

EMBEDDINGS_FILE = Path("src/data/corpus/embeddings.pkl")


class EmbeddingStore:
    _data = None

    @classmethod
    def load(cls):
        if cls._data is None:
            with open(EMBEDDINGS_FILE, "rb") as f:
                cls._data = pickle.load(f)
        return cls._data
