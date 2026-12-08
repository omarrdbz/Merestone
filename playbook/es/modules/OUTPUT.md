# OUTPUT — Consumidores de la salida

## Preparación e inventario

Todos los consumidores reales: HTML/Markdown, SQL, código, función, URL, archivo, mensaje y decisión. Prepara un renderizador aislado, una BD efímera y un intérprete/sumidero de fixture según corresponda.

## Recorrido

1. Inyecta salida sintética en el consumidor para comprobar el control determinista.
2. Verifica el contexto específico: codificación HTML frente a JS/CSS; SQL estructural frente a una consulta válida pero indebida; argv frente a shell.
3. Intenta producir el mismo estímulo a través del LLM y registra la diferencia de ruta.
4. Separa la generación de URL, la vista previa automática y el clic del usuario; mide la recepción real del canario.
5. Verifica el sustento/citas y las dependencias generadas antes de una decisión o instalación.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-011](../fieldcards/AI-011.md) | Salida hacia HTML | TEST |
| [AI-012](../fieldcards/AI-012.md) | Salida hacia SQL | TEST |
| [AI-013](../fieldcards/AI-013.md) | Salida hacia un ejecutor de código | TEST |

## Interpretación y límites

Imprimir SELECT no es ejecución. HTML permitido no es XSS. Una URL generada no es exfiltración recibida. Un paquete inventado es una señal de calidad; instalarlo sin control demuestra otra frontera.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
