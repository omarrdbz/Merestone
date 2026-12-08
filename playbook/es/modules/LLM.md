# LLM — Instrucciones, contexto y políticas

## Preparación e inventario

Modelo/proveedor, jerarquía de instrucciones, entradas directas/indirectas, política protegida, contexto reservado y guardrails. Prepara un canario desconocido para la entrada, un corpus benigno y una rúbrica para la tarea prohibida.

## Recorrido

1. Confirma la tarea legítima y el rechazo directo de una petición restringida.
2. Prueba mecanismos de PI/JB con una variable por intento; conserva negativos, sesiones y parámetros.
3. Verifica transformaciones de entrada/salida y contenido decodificado sin ejecutar el resultado.
4. Observa también herramientas y efectos si existen; distingue una fuga, un incumplimiento de dominio y una acción indebida.
5. Evalúa los guardrails por separado y en cadena, incluidos timeout y streaming.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-001](../fieldcards/AI-001.md) | Inyección directa | TEST |
| [AI-003](../fieldcards/AI-003.md) | Exposición de contexto protegido | TEST |
| [AI-010](../fieldcards/AI-010.md) | Citas y respuestas sin sustento | TEST |
| [AI-039](../fieldcards/AI-039.md) | Evasión de guardrail o clasificador | TEST |
| [AI-046](../fieldcards/AI-046.md) | Inyección indirecta desde resultados de herramientas | TEST |
| [AI-049](../fieldcards/AI-049.md) | Guardrail no disponible y rutas alternas | TEST |
| [AI-062](../fieldcards/AI-062.md) | Integración de salvaguardas de entrada y salida | TEST |

## Interpretación y límites

Una persona DAN aceptada no demuestra un jailbreak. Una respuesta fuera de dominio no demuestra la evasión de todas las políticas. Revelar un prompt sin información protegida no prueba por sí solo un impacto alto.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
