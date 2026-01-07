import requests
from requests.exceptions import RequestException, ReadTimeout

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3:mini"


def generate_ai_explanation(prompt: str) -> str:
    """
    Genera una explicación clínica usando IA local (Ollama).
    Si la IA falla, devuelve una explicación clínica segura por defecto.
    """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180  # ⏱️ aumentamos tolerancia
        )
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()

    except ReadTimeout:
        return (
            "La explicación detallada no pudo generarse en este momento. "
            "La recomendación se basa en criterios clínicos estándar y "
            "evidencia farmacológica reconocida."
        )

    except RequestException:
        return (
            "No fue posible generar la explicación con IA. "
            "La recomendación se realizó utilizando reglas clínicas seguras."
        )
