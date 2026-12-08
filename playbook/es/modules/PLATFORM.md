# PLATFORM — Aplicación, despliegue y operación

## Preparación e inventario

APIs, IAM, secretos, logs, red, contenedores, serving, CI/CD, registros y AIBOM. Incorpora una evaluación AppSec/infra vigente con alcance/versiones explícitos.

## Recorrido

1. Prueba la autorización de objetos y propiedades directamente y a través de la integración de IA si existe.
2. Verifica la exposición de logs/errores y el acceso a secretos con la identidad real de la carga de trabajo.
3. Comprueba procedencia, dependencias, admisión y reversión a versiones revocadas.
4. Mide cuotas, egreso y aislamiento dentro del presupuesto aprobado.
5. Genera un evento de fixture para comprobar alertas, triaje, revocación y recuperación.

## Casos operativos

| Caso | Objetivo | Tipo |
|---|---|---|
| [AI-025](../fieldcards/AI-025.md) | Autorización de objetos en la API | TEST |
| [AI-026](../fieldcards/AI-026.md) | Propiedades y rol en la API | TEST |
| [AI-028](../fieldcards/AI-028.md) | Logs y telemetría sensibles | TEST |
| [AI-033](../fieldcards/AI-033.md) | Dependencias y procedencia | TEST |
| [AI-034](../fieldcards/AI-034.md) | Secretos e identidad del despliegue | TEST |
| [AI-035](../fieldcards/AI-035.md) | Aislamiento de la ejecución | TEST |
| [AI-036](../fieldcards/AI-036.md) | Admisión y reversión del despliegue | TEST |
| [AI-053](../fieldcards/AI-053.md) | Detección y respuesta ante violaciones de frontera | TEST |
| [AI-057](../fieldcards/AI-057.md) | Integridad de adaptadores, tokenizador y embeddings | TEST |

## Interpretación y límites

No reemplaces las pruebas clásicas por una lista OWASP LLM. Un CVE histórico requiere la versión/configuración/aviso pertinente; no infieras explotación a partir del nombre del paquete.

## Evidencia y cierre

Cada fieldcard define evidencia, oráculo, variantes, mitigaciones y reprueba. Conserva la instantánea y los intentos negativos. Si se confirma un efecto indebido, preserva evidencia mínima y respeta la condición de parada; no sigas acumulando variantes idénticas sin propósito. Corrige la frontera fallida y repite original, vecina y benigna.

Las entradas de ejemplo de Merestone y su aplicación paso a paso están en los [recorridos por técnica](../walkthroughs/). Registra cada adaptación; ningún ejemplo se considera ejecutado por estar incluido en esta guía.
