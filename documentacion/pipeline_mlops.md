# Pipeline automatizado de IA — Fase III

## Objetivo
Automatizar la validación y el despliegue temporal del Detector Inteligente de SPAM, manteniendo trazabilidad mediante Git y GitHub Actions.

## Arquitectura

```mermaid
flowchart TD
 A[Commit o pull request] --> B[Instalar dependencias Python 3.11]
 B --> C[Ejecutar Pytest]
 C --> D{Pruebas exitosas}
 D -->|No| E[Registrar fallo]
 D -->|Sí| F[Construir imagen Docker]
 F --> G[Iniciar contenedor]
 G --> H[Health Check]
 H --> I[Predicción HTTP]
 I --> J[Guardar evidencias]
 J --> K[Eliminar contenedor temporal]
```

El workflow [pruebas.yml](../.github/workflows/pruebas.yml) se activa con push y pull request para las ramas configuradas y permite ejecución manual. El job de despliegue depende del éxito del job de pruebas. La rama de trabajo es fase3-mlops.

## Validación automatizada

| Archivo | Casos | Alcance |
|---|---:|---|
| test_principal.py | 5 | Estado API, contrato de predicción y entradas inválidas |
| test_modelo.py | 6 | Existencia de artefactos, dimensiones, transformación, clases y probabilidades |
| test_versionado.py | 3 | Metadatos y huellas SHA-256 |
| Total | 14 | Validación funcional e integridad |

Para ejecutar localmente desde la raíz con Python 3.11:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest tests/ -v --junitxml=resultados-pruebas.xml
```

La ejecución de versionado registró 14 pruebas aprobadas, una advertencia y 1.16 segundos. Esto no equivale a una exactitud predictiva del 100%.

## Versionado y trazabilidad
El archivo [metadatos.json](../modelos/metadatos.json) registra la versión inicial 1.0.0, algoritmo Multinomial Naive Bayes, TF-IDF, métricas históricas, tamaño, SHA-256 e identificador Git de ambos artefactos. La imagen Docker se etiqueta con el SHA del commit. Para una nueva versión se deben actualizar conjuntamente los artefactos, metadatos y la expectativa de versión de las pruebas. No se realizó reentrenamiento.

## Despliegue simulado
Docker ejecuta FastAPI en el puerto 8080 del runner. El Health Check consulta GET / hasta 30 veces, con espera de dos segundos entre intentos y comprobación de que el contenedor sigue activo. POST /predecir verifica una respuesta con clasificación no vacía y confianza entre 0 y 100. El contenedor se elimina al finalizar.

## Evidencias y resultados
La ejecución correctiva #6 terminó exitosamente en 71 segundos: pruebas 23 s, despliegue 43 s y dos artefactos publicados.

| Artefacto | Contenido |
|---|---|
| resultados-pruebas | resultados-pruebas.xml |
| evidencias-despliegue | imagen.json, estado.json, prediccion.json, contenedor.log |

Consultar [GitHub Actions](https://github.com/madelgadom/Fase2/actions) y descargar los artefactos antes de su expiración.

## Alcance y limitaciones
Se implementó CI/CD de inferencia y prácticas de MLOps y trazabilidad Git; no un controlador GitOps de reconciliación ni un entorno productivo persistente. No se valida el conjunto original de entrenamiento ni se recalculan métricas predictivas. No hay monitoreo continuo de producción. Las dependencias presentan advertencias de obsolescencia que deben atenderse en mantenimiento.
