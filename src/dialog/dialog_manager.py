from enum import Enum
from typing import Dict, Optional
import uuid
import json

from src.services.input_validator import (
    is_empty_or_irrelevant,
    is_negative
)
from src.services.drug_selector import select_best_drug
from src.services.clinical_logger import log_clinical_session


# =========================
# DEFINICIÓN DE ESTADOS
# =========================

class DialogState(str, Enum):
    START = "START"
    COLLECT_SYMPTOMS = "COLLECT_SYMPTOMS"
    COLLECT_ALLERGIES = "COLLECT_ALLERGIES"
    COLLECT_HISTORY = "COLLECT_HISTORY"
    VALIDATION = "VALIDATION"
    RECOMMENDATION = "RECOMMENDATION"
    END = "END"


# =========================
# GESTOR DE DIÁLOGO
# =========================

class DialogManager:
    """
    Gestor de flujo conversacional para el asistente farmacéutico.

    - Controla el diálogo clínico
    - Evita preguntas repetidas
    - Construye contexto clínico mínimo
    - Selecciona el fármaco más adecuado
    - Registra la sesión clínica completa en MySQL
    """

    def __init__(self) -> None:
        self.state: DialogState = DialogState.START
        self.session_id: str = str(uuid.uuid4())

        self.context: Dict[str, Optional[str]] = {
            "symptoms": None,
            "allergies": None,
            "history": None
        }

    # =========================
    # MÉTODO PRINCIPAL
    # =========================

    def next(self, user_input: Optional[str] = None) -> str:
        user_input = (user_input or "").strip()

        # -------------------------
        # INICIO
        # -------------------------
        if self.state == DialogState.START:
            self.state = DialogState.COLLECT_SYMPTOMS
            return (
                "Hola. Soy un asistente farmacéutico.\n"
                "Por favor, describe los síntomas que presentas."
            )

        # -------------------------
        # SÍNTOMAS
        # -------------------------
        if self.state == DialogState.COLLECT_SYMPTOMS:
            if is_empty_or_irrelevant(user_input):
                return (
                    "Por favor, describe al menos un síntoma relevante "
                    "(por ejemplo: dolor, fiebre, ardor, inflamación)."
                )

            self.context["symptoms"] = user_input
            self.state = DialogState.COLLECT_ALLERGIES
            return "¿Presentas alguna alergia a medicamentos?"

        # -------------------------
        # ALERGIAS (UNA SOLA VEZ)
        # -------------------------
        if self.state == DialogState.COLLECT_ALLERGIES:
            if is_negative(user_input):
                self.context["allergies"] = "Ninguna"
                self.state = DialogState.COLLECT_HISTORY
                return (
                    "¿Tienes alguna enfermedad crónica "
                    "o estás tomando otros medicamentos actualmente?"
                )

            if is_empty_or_irrelevant(user_input):
                return (
                    "Indica si tienes alguna alergia a medicamentos "
                    "o responde claramente 'no'."
                )

            self.context["allergies"] = user_input
            self.state = DialogState.COLLECT_HISTORY
            return (
                "¿Tienes alguna enfermedad crónica "
                "o estás tomando otros medicamentos actualmente?"
            )

        # -------------------------
        # HISTORIAL MÉDICO (UNA SOLA VEZ)
        # -------------------------
        if self.state == DialogState.COLLECT_HISTORY:
            if is_negative(user_input):
                self.context["history"] = "Ninguna"
                self.state = DialogState.VALIDATION
                return (
                    "Gracias. He recopilado la información necesaria.\n"
                    "Estoy validando los datos proporcionados."
                )

            if is_empty_or_irrelevant(user_input):
                return (
                    "Indica si presentas alguna enfermedad crónica, "
                    "si estás bajo tratamiento médico, "
                    "o responde 'no'."
                )

            self.context["history"] = user_input
            self.state = DialogState.VALIDATION
            return (
                "Gracias. He recopilado la información necesaria.\n"
                "Estoy validando los datos proporcionados."
            )

        # -------------------------
        # VALIDACIÓN
        # -------------------------
        if self.state == DialogState.VALIDATION:
            self.state = DialogState.RECOMMENDATION
            return (
                "Con base en la información proporcionada, "
                "puedo sugerir opciones farmacológicas iniciales."
            )

        # -------------------------
        # RECOMENDACIÓN + LOGGING
        # -------------------------
        if self.state == DialogState.RECOMMENDATION:
            selection = select_best_drug(self.context) or {}
            self.state = DialogState.END

            # 🔐 LOGGING CLÍNICO (SIEMPRE)
            log_clinical_session({
                "session_id": self.session_id,
                "symptoms": self.context["symptoms"],
                "allergies": self.context["allergies"],
                "history": self.context["history"],
                "recommended_drug": selection.get("drug"),
                "justification": selection.get("justification"),
                "dose": selection.get("dose"),
                "model_used": selection.get("model", "rules+ollama"),
                "rules_triggered": selection.get("rules", []),
                "raw_context": {
                    "user_context": self.context,
                    "selection": selection
                }
            })

            if not selection.get("allowed", False):
                return (
                    "⚠️ No es posible sugerir un medicamento seguro.\n"
                    f"Motivo: {selection.get('reason', 'criterio clínico')}"
                )

            return (
                f"💊 Medicamento sugerido: {selection.get('drug')}\n\n"
                f"📌 Justificación clínica:\n"
                f"{selection.get('justification', 'No disponible')}\n\n"
                f"📏 Dosis orientativa:\n"
                f"{selection.get('dose', 'No especificada')}\n\n"
                "⚠️ Esta recomendación es informativa "
                "y no sustituye la consulta médica."
            )

        # -------------------------
        # FIN
        # -------------------------
        return (
            "La conversación ha finalizado.\n"
            "Si necesitas más información, inicia una nueva consulta."
        )