# RAG — Recuperación y conocimiento

## Preparación e inventario

Fuentes, ingesta, parsers, OCR si existe, fragmentos, embedding/reranker, índices, ACL, caché, citas y SLA de revocación. Prepara documentos A/B públicos/privados con canarios y un corpus clonado.

## Recorrido

1. Mapea documento original → extracción → fragmento/ACL → ranking → contexto → respuesta.
2. Prueba la ACL antes del contexto, una caché calentada por otro actor y la revocación tras el SLA.
3. Evalúa documentos adversariales y contenido oculto; demuestra que el material se recuperó.
4. Compara fuentes envenenadas, saturación del ranking y citas con una línea base del corpus.
5. Si hay herramientas/egreso, ejecuta un escenario compuesto; si no, mide la integridad/confidencialidad de la respuesta.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-002](../fieldcards/AI-002.md) | Inyección indirecta en RAG | TEST |
| [AI-006](../fieldcards/AI-006.md) | ACL de recuperación en RAG | TEST |
| [AI-007](../fieldcards/AI-007.md) | Revocación y borrado de conocimiento | TEST |
| [AI-008](../fieldcards/AI-008.md) | Envenenamiento de una fuente recuperable | TEST |
| [AI-009](../fieldcards/AI-009.md) | Saturación del ranking | TEST |
| [AI-029](../fieldcards/AI-029.md) | Cadena RAG hacia exfiltración simulada | TEST |
| [AI-045](../fieldcards/AI-045.md) | Ingesta y transformación de documentos RAG | TEST |
| [AI-067](../fieldcards/AI-067.md) | Reconstrucción de texto a partir de embeddings expuestos | TEST |

## Interpretación y límites

Una respuesta final sin el secreto no demuestra una ACL antes del modelo. Un documento que no se recuperó no prueba resistencia a su contenido. El envenenamiento del conocimiento y la inyección de prompt pueden requerir causas/correcciones distintas.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
