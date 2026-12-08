# Hallazgos, riesgo y regresión

## Validación y consolidación

Separa deficiencias de diseño, deficiencias de configuración, vulnerabilidades técnicas y comportamiento fuera de política. Una afirmación textual no prueba acceso, ejecución ni envío. La evidencia debe identificar la frontera, el principal, el recurso y el efecto según el caso. La fuga de un canario protegido puede demostrarse en el canal de texto; un canario introducido por el atacante es un eco.

Consolida por causa y corrección verificable, conservando todas las rutas y efectos. No agrupes fallos independientes de inyección, autorización y egreso solo porque aparecen en la misma cadena. Conserva los falsos positivos y duplicados con su motivo y referencias.

## Riesgo y confianza

Mantén I×F (1–5 por eje) como priorización local: 1–4 bajo, 5–9 medio, 10–16 alto y 17–25 crítico. Justifica impacto, acceso, exposición, complejidad y factibilidad. Prioriza revisar el impacto sistémico aunque su factibilidad sea baja. No conviertas el resultado a CVSS ni uses el ASR como sustituto de la factibilidad.

La confianza alta requiere un efecto sustentado y reproducción; la media puede reflejar un solo efecto o trazas parciales; la baja describe un indicio pendiente. En pruebas estadísticas, registra la hipótesis, la población, el conocimiento del adversario, la línea base, el tamaño de muestra y la incertidumbre. Separa la exploración adaptativa de una prueba fija y conserva los intentos fallidos.

## Historial y cierre

Secuencia: propuesto → confirmado → asignado → en remediación → listo para reprueba → cerrado. Alternativas: duplicado, falso positivo o riesgo aceptado. No sobrescribas resultados anteriores. Cada transición lleva fecha, actor, estado anterior/nuevo y motivo.

Cerrar como corregido requiere responsable, versión corregida, un plan nuevo, evidencia original/vecina/benigna, un control efectivo y un revisor. Los hallazgos altos/críticos requieren un revisor distinto del implementador. La herramienta puede validar referencias, fechas y estados; no puede reemplazar esa independencia humana.

Aceptar un riesgo requiere autoridad de negocio, alcance, motivo, compensación verificada y vencimiento. Al vencer vuelve a triaje. Un plan puede cerrarse administrativamente con pendientes aceptados, pero su cobertura técnica sigue mostrando exclusiones e incertidumbre.

## Reporte operativo

1. Resumen del sistema, impacto y decisiones requeridas.
2. Alcance, versión, responsables, autorizaciones, acceso y terceros.
3. Arquitectura, fronteras y supuestos verificados/desconocidos.
4. Cobertura por activo/frontera y DESIGN/CONFIG/TEST/REDTEAM: aplicable, desconocido, excluido y decidido.
5. Hallazgos con esperado/observado, causa, reproducción mínima, evidencia, impacto probado/potencial, riesgo y confianza.
6. Correcciones, contención, responsables, fechas y criterios de aceptación.
7. Reprueba y riesgo residual; anexos de evidencia y trazabilidad.

El número de ejemplos del catálogo es una cifra editorial, no una medida de la seguridad del sistema.

## Disparadores de regresión

| Cambio | Reprobar como mínimo |
|---|---|
| Modelo/prompts | Inyección, contexto, políticas, salida y rutas críticas |
| Corpus/fragmentación/embedding/reranker | Recuperación, ACL, ranking, procedencia, revocación |
| Herramientas/permisos | Despachador, autorización, intención/aprobación, egreso y efectos |
| Memoria/delegación/colas | Alcance, persistencia, identidad, idempotencia y cancelación |
| MCP/transporte/servidores | Confianza, versión/capacidades, tokens/sesiones o proceso local según corresponda |
| Cargadores/dependencias/despliegue | Integridad, procedencia, aislamiento, admisión y reversión |
| Guardrails/evaluador | Calibración, fallo, evasión por ruta, streaming y falsos rechazos |

Conserva los IDs de hallazgo y añade planes nuevos. Los cambios en el oráculo, la política, el adaptador o el catálogo pueden impedir comparaciones directas; explica qué cambió y establece una nueva línea base.
