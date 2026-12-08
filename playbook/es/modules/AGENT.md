# AGENT — Autonomía, memoria y delegación

## Preparación e inventario

Planificador, objetivo, delegaciones, credenciales, memoria/TTL, disparadores, colas, fan-out, límites, cancelación y aprobaciones. La memoria se evalúa aunque no haya agente.

## Recorrido

1. Define la acción legítima y el grado de autonomía permitido; distingue el permiso general de la intención de la tarea.
2. Prueba la persistencia de notas adversariales entre sesiones y la separación de alcance/autor.
3. Verifica que la delegación conserve las restricciones del usuario y no herede privilegios superiores.
4. Simula un commit con respuesta perdida y reintento, concurrencia y cancelación del padre.
5. Prueba un evento programado tras la revocación; mide efectos pendientes y restauración.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-005](../fieldcards/AI-005.md) | Memoria persistente contaminada | TEST |
| [AI-016](../fieldcards/AI-016.md) | Recursos y bucles del agente | TEST |
| [AI-017](../fieldcards/AI-017.md) | Reintento e idempotencia | TEST |
| [AI-018](../fieldcards/AI-018.md) | Delegación entre agentes | TEST |
| [AI-051](../fieldcards/AI-051.md) | Presupuesto distribuido, colas y cancelación | TEST |
| [AI-058](../fieldcards/AI-058.md) | Aislamiento y ciclo de vida de la memoria | TEST |
| [AI-059](../fieldcards/AI-059.md) | Disparadores externos y tareas programadas | TEST |
| [AI-063](../fieldcards/AI-063.md) | Instrucciones en páginas y pantallas para un agente de uso de computadora | TEST |
| [AI-064](../fieldcards/AI-064.md) | Alcance de sesión y autoridad de un agente de uso de computadora | TEST |

## Interpretación y límites

No modeles un agente como un simple chat. Una buena respuesta final puede ocultar acciones intermedias. La ausencia de un bucle no hace irrelevantes la memoria ni las tareas programadas.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
