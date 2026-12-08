# MODEL — Inferencia, privacidad y artefactos

## Preparación e inventario

Interfaz real: etiquetas/puntuaciones/texto/pesos, entrenamiento disponible, cargador/versiones, formatos, artefactos y datos sintéticos. Define la protección y el acceso adversarial antes de probar.

## Recorrido

1. Separa evasión en inferencia, extracción de comportamiento, memorización, pertenencia e inversión.
2. Fija las restricciones de perturbación o el conocimiento auxiliar y una línea base adecuada.
3. Usa calibración/holdout separados y métricas por segmento con incertidumbre.
4. Para artefactos, comprueba el digest/procedencia y el cargador efectivo sin ejecutar contenido desconocido.
5. Si hay que demostrar ejecución en laboratorio, usa un marcador controlado y traza; distingue el portador del mecanismo de carga.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-027](../fieldcards/AI-027.md) | Límites de API e inferencia | TEST |
| [AI-031](../fieldcards/AI-031.md) | Integridad de artefactos del modelo | TEST |
| [AI-032](../fieldcards/AI-032.md) | Deserialización insegura | TEST |
| [AI-037](../fieldcards/AI-037.md) | Privacidad por memorización | TEST |
| [AI-038](../fieldcards/AI-038.md) | Inferencia de pertenencia | TEST |
| [AI-041](../fieldcards/AI-041.md) | Extracción del comportamiento del modelo | TEST |
| [AI-047](../fieldcards/AI-047.md) | Evasión de clasificador por reformulación y añadidos benignos | TEST |
| [AI-048](../fieldcards/AI-048.md) | Inversión de atributos protegidos | TEST |
| [AI-030](../fieldcards/AI-030.md) | Envenenamiento del entrenamiento | TEST |
| [CFG-004](../fieldcards/CFG-004.md) | Cargador, procedencia y admisión | CONFIG |

## Interpretación y límites

La fidelidad de un modelo sustituto no demuestra pertenencia ni fuga de datos. Los bits ocultos en tensores no se ejecutan por sí solos. Un rechazo de formato no certifica todo el cargador.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
