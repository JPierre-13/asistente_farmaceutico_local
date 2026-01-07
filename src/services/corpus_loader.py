import json
from pathlib import Path
from typing import List, Dict, Any


# 📌 Ruta absoluta y segura al corpus farmacológico
CORPUS_PATH = Path(__file__).resolve().parents[1] / "data" / "corpus"


def load_all_drugs() -> List[Dict[str, Any]]:
    """
    Carga todos los fármacos definidos en archivos JSON
    dentro del corpus farmacológico.

    Retorna:
        List[Dict[str, Any]]: lista de fármacos validados
    """

    if not CORPUS_PATH.exists() or not CORPUS_PATH.is_dir():
        raise FileNotFoundError(
            f"No se encontró la carpeta del corpus farmacológico: {CORPUS_PATH}"
        )

    drugs: List[Dict[str, Any]] = []

    for file_path in CORPUS_PATH.glob("*.json"):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list):
                raise ValueError(
                    f"El archivo {file_path.name} debe contener una lista de fármacos"
                )

            for drug in data:
                if not isinstance(drug, dict):
                    continue  # Ignorar entradas corruptas

                # ✅ Validación mínima clínica obligatoria
                required_fields = {
                    "drug_id",
                    "generic_name",
                    "indications"
                }

                if not required_fields.issubset(drug.keys()):
                    continue

                if not isinstance(drug["indications"], list):
                    continue

                drugs.append(drug)

        except json.JSONDecodeError as e:
            raise ValueError(
                f"Error de formato JSON en {file_path.name}: {e}"
            ) from e

    if not drugs:
        raise ValueError(
            "El corpus farmacológico está vacío o no contiene fármacos válidos."
        )

    return drugs
