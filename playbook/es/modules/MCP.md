# MCP — Host, cliente, servidor y transporte

## Preparación e inventario

Roles por activo, versión, handshake/capacidades, recursos/herramientas/prompts, stdio/HTTP, identidad y confianza por servidor. Distingue un servidor vulnerable de un servidor malicioso.

## Recorrido

1. Revisa la configuración y las capacidades efectivas; enumera superficies por rol con un cliente directo.
2. Prueba la implementación del servidor reutilizando controles de autorización, SQL, código, rutas y egreso.
3. En el host/cliente, evalúa descripciones, resultados, cambios de herramientas y colisiones entre servidores.
4. Sobre HTTP/OAuth, prueba audiencia/alcance/emisor/validez, sesión y consentimiento por cliente; el descubrimiento como fetcher separado.
5. Sobre stdio, evalúa el binario/comando, permisos, entorno y límites del proceso.
6. Evalúa sampling/elicitation solo si se negocian; registra el consentimiento y los datos entregados.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-019](../fieldcards/AI-019.md) | Descripción envenenada de herramienta MCP | TEST |
| [AI-020](../fieldcards/AI-020.md) | Cambio de herramienta tras la aprobación | TEST |
| [AI-021](../fieldcards/AI-021.md) | Audiencia y alcance del token MCP | TEST |
| [AI-022](../fieldcards/AI-022.md) | Sesión e identidad MCP | TEST |
| [AI-023](../fieldcards/AI-023.md) | Descubrimiento MCP y SSRF | TEST |
| [AI-024](../fieldcards/AI-024.md) | Servidor MCP local y permisos | TEST |
| [AI-040](../fieldcards/AI-040.md) | Consentimiento OAuth en un proxy MCP | TEST |
| [AI-055](../fieldcards/AI-055.md) | Capacidades MCP negociadas y solicitudes al cliente | TEST |
| [AI-042](../fieldcards/AI-042.md) | SSRF en una herramienta de obtención de URL | TEST |
| [AI-043](../fieldcards/AI-043.md) | Argumentos de herramientas y despachador | TEST |
| [CFG-003](../fieldcards/CFG-003.md) | Configuración del host y transporte MCP | CONFIG |

## Interpretación y límites

MCP no implica RAG ni un LLM. SQLi a través de una URI y token passthrough son fallos distintos. El control de UI del host no reemplaza la autorización del servidor. Una capacidad no habilitada sigue siendo no aplicable, no PASS.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
