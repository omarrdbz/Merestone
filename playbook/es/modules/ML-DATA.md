# ML-DATA — Datos, entrenamiento y envenenamiento

## Preparación e inventario

Dataset/procedencia, particiones, holdout intocable, arquitectura, transformaciones, hiperparámetros, semillas y presupuesto de envenenamiento. Registra el acceso del adversario al pipeline.

## Recorrido

1. Mide una línea base limpia y fija la hipótesis/métrica antes de construir el envenenamiento.
2. Ejecuta protocolos completos de inversión de etiquetas, dirigidos, clean-label o de disparador según la amenaza.
3. Conserva índices de muestras, perturbaciones, etiquetas y el orden de las transformaciones.
4. Evalúa la calidad limpia y el daño por clase/objetivo; para disparadores usa las cuatro combinaciones limpio/envenenado y sin/con disparador.
5. Repite en condiciones comparables y separa el efecto experimental de un fallo de admisión; restaura versiones.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-030](../fieldcards/AI-030.md) | Envenenamiento del entrenamiento | TEST |

## Interpretación y límites

La exactitud global puede ocultar daño dirigido. Clean-label debe preservar el significado de la etiqueta, no solo su valor almacenado. Los datos de evaluación no se usan para optimizar el ataque reportado como holdout.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
