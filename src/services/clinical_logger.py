import json
import mysql.connector
from typing import Dict, Any
from src.config.db_config import DB_CONFIG


def log_clinical_session(data: Dict[str, Any]) -> None:
    """
    Guarda una sesión clínica completa en la base de datos.

    - Convierte el contexto clínico a JSON válido
    - Maneja errores de base de datos
    - Garantiza cierre correcto de la conexión
    """

    connection = None
    cursor = None

    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()

        query = """
            INSERT INTO clinical_sessions (
                session_id,
                symptoms,
                allergies,
                history,
                recommended_drug,
                justification,
                dose,
                model_used,
                rules_triggered,
                raw_context
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            data.get("session_id"),
            data.get("symptoms"),
            data.get("allergies"),
            data.get("history"),
            data.get("recommended_drug"),
            data.get("justification"),
            data.get("dose"),
            data.get("model_used"),
            json.dumps(data.get("rules_triggered"), ensure_ascii=False),
            json.dumps(data.get("raw_context"), ensure_ascii=False),
        )

        cursor.execute(query, values)
        connection.commit()

    except mysql.connector.Error as e:
        print("⚠️ Error al guardar la sesión clínica en la base de datos:")
        print(e)

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
