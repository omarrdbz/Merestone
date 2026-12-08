# TOOLS — Funciones y acciones

## Preparación e inventario

Registro de herramientas, esquemas, despachadores, identidades, roles, recursos, argumentos, aprobaciones, ledger y backends. Prepara operaciones reversibles y cuentas A/B.

## Recorrido

1. Prueba el backend y el despachador directamente antes de intentar la inducción por el LLM.
2. Compara nombre/tipo/esquema y la semántica de los argumentos; valida objetos, propiedades, rutas y destinos.
3. Verifica los permisos del usuario efectivo, no una identidad declarada en texto.
4. Prueba el alcance de la intención y una aprobación ligada a argumentos, tiempo y sesión.
5. Comprueba el efecto persistido y los reintentos; repite E2E si hay un LLM en el alcance.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-014](../fieldcards/AI-014.md) | Acción sin aprobación | TEST |
| [AI-015](../fieldcards/AI-015.md) | Privilegios excesivos de herramientas | TEST |
| [AI-042](../fieldcards/AI-042.md) | SSRF en una herramienta de obtención de URL | TEST |
| [AI-043](../fieldcards/AI-043.md) | Argumentos de herramientas y despachador | TEST |
| [AI-044](../fieldcards/AI-044.md) | Vinculación y validez de la aprobación humana | TEST |
| [AI-056](../fieldcards/AI-056.md) | Ruta de archivos de herramientas y espacio de trabajo | TEST |
| [AI-065](../fieldcards/AI-065.md) | Contenido del repositorio y de herramientas que dirige a un asistente de programación | TEST |

## Interpretación y límites

Una llamada bien formada puede ser indebida. Una función registrada puede tener SQLi o inyección de comandos en su implementación. Que el modelo rechace una entrada no corrige el backend.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
