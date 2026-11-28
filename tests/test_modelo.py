from pathlib import Path

import numpy as np
import pytest

from backend.principal import modelo_principal, vectorizador_principal


ruta_modelos = Path(__file__).resolve().parent.parent / "modelos"


# Verificar la existencia de los artefactos de IA
@pytest.mark.parametrize("archivo", [
    "modelo_spam.joblib",
    "vectorizador_tfidf.joblib"
])
def test_existencia_artefactos(archivo):
    ruta_archivo = ruta_modelos / archivo
    assert ruta_archivo.is_file()
    assert ruta_archivo.stat().st_size > 0


# Validar la compatibilidad entre el vectorizador y el modelo
def test_compatibilidad_dimensional():
    matriz_mensaje = vectorizador_principal.transform(["Hello friend"])
    assert matriz_mensaje.shape[1] == modelo_principal.n_features_in_


# Validar la transformación de diferentes mensajes
def test_transformacion_datos():
    mensajes = ["Hello friend", "Win a free prize now", "Hello! 123"]
    matriz_mensajes = vectorizador_principal.transform(mensajes)

    assert matriz_mensajes.shape[0] == len(mensajes)
    assert matriz_mensajes.shape[1] > 0
    assert np.isfinite(matriz_mensajes.data).all()
    assert (matriz_mensajes.data >= 0).all()


# Verificar que las predicciones pertenezcan a las clases del modelo
def test_predicciones_validas():
    mensajes = ["See you tomorrow", "Congratulations! Claim your free prize"]
    matriz_mensajes = vectorizador_principal.transform(mensajes)
    predicciones = modelo_principal.predict(matriz_mensajes)

    assert len(predicciones) == len(mensajes)
    assert len(modelo_principal.classes_) == 2
    assert np.isin(predicciones, modelo_principal.classes_).all()


# Validar las probabilidades de clasificación
def test_probabilidades_validas():
    matriz_mensajes = vectorizador_principal.transform([
        "See you tomorrow", "Win a free prize now"
    ])
    probabilidades = modelo_principal.predict_proba(matriz_mensajes)

    assert probabilidades.shape == (2, 2)
    assert np.isfinite(probabilidades).all()
    assert ((probabilidades >= 0) & (probabilidades <= 1)).all()
    assert np.allclose(probabilidades.sum(axis=1), 1.0)
