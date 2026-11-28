import hashlib
import json
from pathlib import Path

import pytest


ruta_principal = Path(__file__).resolve().parent.parent
metadatos = json.loads(
    (ruta_principal / "modelos" / "metadatos.json").read_text(encoding="utf-8")
)


def test_metadatos_version():
    assert metadatos["version"] == "1.0.0"
    assert {artefacto["archivo"] for artefacto in metadatos["artefactos"]} == {
        "modelos/modelo_spam.joblib",
        "modelos/vectorizador_tfidf.joblib"
    }


@pytest.mark.parametrize("artefacto", metadatos["artefactos"],
                         ids=lambda artefacto: artefacto["archivo"])
def test_integridad_sha256(artefacto):
    contenido = (ruta_principal / artefacto["archivo"]).read_bytes()

    assert len(contenido) == artefacto["bytes"]
    assert hashlib.sha256(contenido).hexdigest() == artefacto["sha256"]
