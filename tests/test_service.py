import tempfile
import unittest
from pathlib import Path

from app.service import TramService


class TramServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.service = TramService(Path(self.temp_dir.name) / "test.db")

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_orients_known_procedure_and_keeps_traceability(self) -> None:
        result = self.service.submit(
            {
                "citizen_name": "Ana Perez",
                "cedula": "1312345678",
                "email": "ana@example.com",
                "description": "Necesito renovar mi cedula vencida.",
                "documents": [
                    {"name": "Cedula de identidad", "valid": True},
                    {"name": "Comprobante de pago", "valid": True},
                ],
            }
        )

        self.assertEqual(result["status"], "ORIENTADO")
        self.assertFalse(result["human_review"])
        self.assertEqual(result["procedure_type"], "renovacion_cedula")
        self.assertEqual(result["guide"]["missing_documents"], [])
        self.assertEqual(len(result["traceability"]), 4)

    def test_unknown_procedure_is_sent_to_human_review(self) -> None:
        result = self.service.submit(
            {
                "citizen_name": "Luis Mora",
                "cedula": "1312345678",
                "email": "luis@example.com",
                "description": "Quiero resolver un caso administrativo que no esta en el catalogo.",
                "documents": [
                    {"name": "Ninguno", "valid": False},
                ],
            }
        )

        self.assertEqual(result["status"], "DERIVADO_A_FUNCIONARIO")
        self.assertTrue(result["human_review"])
        self.assertEqual(result["procedure_type"], None)
        self.assertEqual(len(self.service.database.pending_human_reviews()), 1)

    def test_manual_escalation_updates_request(self) -> None:
        created = self.service.submit(
            {
                "citizen_name": "Sofia Diaz",
                "cedula": "1312345678",
                "email": "sofia@example.com",
                "description": "Necesito certificado de antecedentes.",
                "documents": [
                    {"name": "Ninguno", "valid": False},
                ],
            }
        )
        result = self.service.escalate(created["id"], "Caso con datos inconsistentes.")

        self.assertIsNotNone(result)
        self.assertEqual(result["status"], "DERIVADO_A_FUNCIONARIO")
        self.assertTrue(result["human_review"])
        self.assertEqual(result["traceability"][-1]["action"], "derivar")
        
    def test_rejects_invalid_email(self) -> None:
        with self.assertRaisesRegex(ValueError, "correo electronico no tiene un formato valido"):
            self.service.submit(
                {
                    "citizen_name": "Ana Perez",
                    "cedula": "1312345558",
                    "email": "correo-invalido",
                    "description": "Necesito renovar mi cedula.",
                    "documents": [],
                }
            )

    def test_rejects_duplicate_documents(self) -> None:
        with self.assertRaisesRegex(ValueError, "No se pueden repetir documentos"):
            self.service.submit(
                {
                    "citizen_name": "Ana Perez",
                    "cedula": "1312345678",
                    "email": "ana@example.com",
                    "description": "Necesito renovar mi cedula.",
                    "documents": [
                        {"name": "Cedula de identidad", "valid": True},
                        {"name": "Cedula de identidad", "valid": True},
                    ],
                }
            )
    
    def test_rejects_invalid_cedula(self) -> None:
        with self.assertRaisesRegex(
            ValueError, "cedula debe tener exactamente 10 digitos"
        ):
            self.service.submit(
                {
                    "citizen_name": "Ana Perez",
                    "cedula": "12345",
                    "email": "ana@example.com",
                    "description": "Necesito renovar mi cedula.",
                    "documents": [
                        {"name": "Cedula de identidad", "valid": True},
                    ],
                }
            )

    def test_rejects_short_description(self) -> None:
        with self.assertRaisesRegex(
            ValueError, "descripcion debe tener al menos 10 caracteres"
        ):
            self.service.submit(
                {
                    "citizen_name": "Ana Perez",
                    "cedula": "1312345678",
                    "email": "ana@example.com",
                    "description": "Cedula",
                    "documents": [
                        {"name": "Cedula de identidad", "valid": True},
                    ],
                }
            )
    def test_rejects_too_long_description(self) -> None:
        with self.assertRaisesRegex(
            ValueError, "descripcion no puede superar los 500 caracteres"
        ):
            self.service.submit(
                {
                    "citizen_name": "Ana Perez",
                    "cedula": "1312345678",
                    "email": "ana@example.com",
                    "description": "a" * 501,
                    "documents": [
                        {"name": "Cedula de identidad", "valid": True},
                    ],
                }
            )

    def test_orients_voting_certificate_request(self) -> None:
        result = self.service.submit(
            {
                "citizen_name": "Maria Lopez",
                "cedula": "1312345678",
                "email": "maria@example.com",
                "description": "Necesito mi certificado de votacion.",
                "documents": [
                    {"name": "Cedula de identidad", "valid": True},
                    {"name": "Correo electronico", "valid": True},
                ],
            }
        )

        self.assertEqual(result["status"], "ORIENTADO")
        self.assertEqual(result["procedure_type"], "certificado_votacion")
        self.assertEqual(result["guide"]["missing_documents"], [])
        
if __name__ == "__main__":
    unittest.main()
