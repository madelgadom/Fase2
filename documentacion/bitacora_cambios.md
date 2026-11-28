# Bitácora de cambios e incidencias — Fase III

Fecha de trabajo: 28 de noviembre de 2026. Rama: fase3-mlops.

## Iteraciones

| Commit | Cambio |
|---|---|
| 565f7f9 | Pruebas de API |
| 286756b | Dependencias de desarrollo |
| b358eae | Integración continua con Pytest |
| a7da8db | Pruebas de integridad y datos de entrada |
| 801e7b9 | Metadatos y huellas de artefactos |
| 0962c6c | Pruebas de versionado |
| e742ca0 | Despliegue simulado Docker |
| 3985da7 | Corrección de Health Check |

## Registro de ejecuciones consultadas

| Ejecución | Commit | Resultado | Evidencia |
|---|---|---|---|
| 6 | `3985da7` | success | [Ejecución](https://github.com/madelgadom/Fase2/actions/runs/46173978848) |
| 5 | `e742ca0` | failure | [Ejecución](https://github.com/madelgadom/Fase2/actions/runs/46173586453) |
| 4 | `0962c6c` | success | [Ejecución](https://github.com/madelgadom/Fase2/actions/runs/46173163089) |
| 3 | `801e7b9` | success | [Ejecución](https://github.com/madelgadom/Fase2/actions/runs/46173157084) |
| 2 | `a7da8db` | success | [Ejecución](https://github.com/madelgadom/Fase2/actions/runs/46171630780) |
| 1 | `b358eae` | success | [Ejecución](https://github.com/madelgadom/Fase2/actions/runs/46171398814) |

## INC-001 — Fallo de Health Check
- Commit afectado: e742ca0.
- Síntoma: curl error 56 (Connection reset by peer), seguido de JSONDecodeError al leer una respuesta vacía.
- Impacto: las pruebas y la construcción Docker finalizaron correctamente; la predicción HTTP no se ejecutó.
- Causa probable: consulta antes de que FastAPI estuviera disponible; no se confirmó la causa raíz mediante registros de arranque.
- Acción correctiva: espera activa de hasta 30 intentos, validación del estado del contenedor, análisis JSON condicionado al éxito HTTP y manejo estricto de errores.
- Commit correctivo: 3985da7.
- Validación: ejecución #6 exitosa, 71 segundos, dos jobs exitosos y dos artefactos.
- Estado: resuelto en el despliegue simulado.

## Mantenimiento pendiente
Actualizar las acciones que advierten sobre Node.js 20 y revisar la advertencia de compatibilidad HTTPX/Starlette. No se observaron fallos de pruebas asociados a estas advertencias.
