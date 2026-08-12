"""Orquestador del sistema multiagente."""

from __future__ import annotations

import json
import re
import uuid
from pathlib import Path
from typing import Any

from .agents import ClassificationAgent, DocumentValidationAgent, GuideAgent, OfficialInformationAgent
from .database import TramDatabase

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class TramService:
    def __init__(self, database_path: str | Path) -> None:
        self.database = TramDatabase(database_path)
        self.database.initialize()
        self.classifier = ClassificationAgent()
        self.information = OfficialInformationAgent()
        self.validator = DocumentValidationAgent()
        self.guide_agent = GuideAgent()

    def submit(self, payload: dict[str, Any]) -> dict[str, Any]:
        citizen_name = str(payload.get("citizen_name", "")).strip()
        cedula = str(payload.get("cedula", "")).strip()
        email = str(payload.get("email", "")).strip()
        description = str(payload.get("description", "")).strip()
        documents = payload.get("documents", [])
        if not citizen_name:
            raise ValueError("El nombre completo es obligatorio.")

        if not cedula:
            raise ValueError("La cedula es obligatoria.")
        
        if not cedula.isdigit() or len(cedula) != 10:
            raise ValueError("La cedula debe tener exactamente 10 digitos.")

        if not email:
            raise ValueError("El correo electronico es obligatorio.")

        if not EMAIL_PATTERN.fullmatch(email):
            raise ValueError("El correo electronico no tiene un formato valido.")

        if not description:
            raise ValueError("La descripcion del tramite es obligatoria.")
        
        if len(description) < 10:
            raise ValueError(
                "La descripcion debe tener al menos 10 caracteres."
            )
            
        if len(description) > 500:
            raise ValueError(
                "La descripcion no puede superar los 500 caracteres."
            )

        if not isinstance(documents, list):
            raise ValueError("Los documentos deben enviarse como una lista.")

        if not documents:
            raise ValueError("Debe declarar al menos un documento para iniciar el tramite.")

        document_names = set()

        for document in documents:
            if not isinstance(document, dict):
                raise ValueError("Cada documento debe contener nombre y estado de validacion.")

            name = str(document.get("name", "")).strip()

            if not name:
                raise ValueError("Cada documento debe tener un nombre.")

            if not isinstance(document.get("valid"), bool):
                raise ValueError("Cada documento debe indicar valid como true o false.")

            normalized_name = name.casefold()

            if normalized_name in document_names:
                raise ValueError("No se pueden repetir documentos.")

            document_names.add(normalized_name)
            document["name"] = name

        procedure_type, confidence = self.classifier.classify(description)
        procedure = self.information.lookup(procedure_type)
        missing = self.validator.validate(procedure, documents)
        guide = self.guide_agent.build(procedure, missing, confidence)
        needs_human_review = procedure is None or confidence < 0.75
        status = "DERIVADO_A_FUNCIONARIO" if needs_human_review else ("PENDIENTE_DOCUMENTOS" if missing else "ORIENTADO")
        record = {
            "code": f"TRAM-{uuid.uuid4().hex[:8].upper()}",
            "citizen_name": citizen_name,
            "cedula": cedula,
            "email": email,
            "description": description,
            "procedure_type": procedure_type,
            "status": status,
            "human_review": int(needs_human_review),
            "guide_json": json.dumps(guide, ensure_ascii=False),
        }
        request_id = self.database.create_request(record, documents)
        self.database.add_audit(request_id, self.classifier.name, "clasificar", f"Tipo: {procedure_type or 'no identificado'}; confianza: {confidence:.2f}")
        self.database.add_audit(request_id, self.information.name, "consultar", "Catalogo de requisitos consultado." if procedure else "No hay coincidencia en el catalogo.")
        self.database.add_audit(request_id, self.validator.name, "validar", f"Documentos pendientes: {len(missing)}")
        self.database.add_audit(request_id, self.guide_agent.name, "generar_guia", guide["message"])
        if needs_human_review:
            self.database.add_audit(request_id, "Orquestador", "derivar", "Derivada automaticamente para supervision humana.")
        return self.database.get_request(request_id) or {}

    def escalate(self, request_id: int, reason: str) -> dict[str, Any] | None:
        request = self.database.get_request(request_id)
        if request is None:
            return None
        self.database.update_status(request_id, "DERIVADO_A_FUNCIONARIO", human_review=True)
        self.database.add_audit(request_id, "Orquestador", "derivar", reason or "Derivacion solicitada por un operador.")
        return self.database.get_request(request_id)
