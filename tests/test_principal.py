from fastapi.testclient import TestClient

from backend.principal import aplicacion


cliente = TestClient(aplicacion)


def test_endpoint_inicio_devuelve_estado_activo():
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "activo"
    assert "Detector Inteligente de SPAM" in respuesta.json()["mensaje"]


def test_endpoint_predecir_devuelve_clasificacion_y_confianza():
    respuesta = cliente.post(
        "/predecir",
        json={"mensaje": "Congratulations! You have won a free prize. Call now!"}
    )

    assert respuesta.status_code == 200
    contenido = respuesta.json()
    assert "clasificacion" in contenido
    assert isinstance(contenido["clasificacion"], str)
    assert contenido["clasificacion"] != ""
    assert "confianza" in contenido
    assert isinstance(contenido["confianza"], (int, float))
    assert 0 <= contenido["confianza"] <= 100


def test_endpoint_predecir_rechaza_mensaje_vacio():
    respuesta = cliente.post(
        "/predecir",
        json={"mensaje": ""}
    )

    assert respuesta.status_code == 422


def test_endpoint_predecir_rechaza_mensaje_con_solo_espacios():
    respuesta = cliente.post(
        "/predecir",
        json={"mensaje": "     "}
    )

    assert respuesta.status_code == 400
    assert respuesta.json()["detail"] == "El mensaje no puede estar vacío"


def test_endpoint_predecir_rechaza_mensaje_mayor_a_5000_caracteres():
    respuesta = cliente.post(
        "/predecir",
        json={"mensaje": "a" * 5001}
    )

    assert respuesta.status_code == 422
