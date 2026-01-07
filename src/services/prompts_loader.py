from pathlib import Path

PROMPTS_PATH = Path("src/services/prompts")


def load_prompt(filename: str) -> str:
    file_path = PROMPTS_PATH / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Prompt no encontrado: {file_path}")

    return file_path.read_text(encoding="utf-8")
