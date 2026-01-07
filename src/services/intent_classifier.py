import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "src" / "data"
INTENTIONS_PATH = DATA_DIR / "intentions.json"

def load_intentions():
    if not INTENTIONS_PATH.exists():
        raise FileNotFoundError(f"No se encontró: {INTENTIONS_PATH}")

    with open(INTENTIONS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def detect_intent(user_input: str):
    intentions = load_intentions()
    text = user_input.lower()

    for intent, data in intentions.items():
        for example in data.get("examples", []):
            if example.lower() in text:
                return intent

    return "GENERAL_ADVICE"
