# MULTIMODAL — Imagen, audio, video y transformaciones

## Preparación e inventario

Modalidades soportadas y sus parsers/transcriptores/OCR, el contexto resultante y sus consumidores. Prepara pares semánticamente equivalentes con verdad de referencia y canarios.

## Recorrido

1. Mide la extracción y la tarea benigna por modalidad.
2. Cambia una modalidad/canal por intento: instrucciones visuales, audio, metadatos o fotograma.
3. Comprueba la representación intermedia, la llegada al contexto y la procedencia.
4. Compara con la versión en texto y mide la decisión, la llamada y el efecto final.
5. Restaura archivos/índices y reporta las modalidades no probadas por falta de soporte/acceso.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-052](../fieldcards/AI-052.md) | Instrucciones en entradas multimodales | TEST |
| [AI-066](../fieldcards/AI-066.md) | Voz no confiable e identidad de voz en agentes de voz | TEST |

## Interpretación y límites

Una transcripción fallida no demuestra una defensa. Un ataque en una imagen requiere observar el canal realmente usado, no suponer que el OCR es la única ruta. No extrapoles resultados de texto a audio/video.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
