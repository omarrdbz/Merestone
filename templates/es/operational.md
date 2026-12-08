# Plantillas operativas

Copia estas plantillas al espacio privado de la evaluación. Los campos entre corchetes se completan antes de aprobar la fase; no uses valores inventados. Los esquemas 3.0 y las reglas de seguimiento acompañan a estas plantillas; la asignación a un gestor de tickets es externa. Los nombres de campos JSON y los estados (`APPLICABLE`, `COMPLETED`, `PASS`…) se mantienen en inglés porque son identificadores.

## A. Acta de alcance y autorización

- ID de evaluación / sistema / responsable / responsable de negocio: [completar]
- Objetivos de seguridad y procesos de negocio protegidos: [completar]
- Entorno y recursos autorizados exactos (URLs, repos, namespaces, modelos, inquilinos): [completar]
- Ventana de evaluación y zona horaria: [inicio/fin]
- Identidades, roles y cuentas de prueba: [completar]
- Actividades permitidas: [leer, modificar fixtures, indexar, ejecutar herramientas, entrenar una copia]
- Exclusiones y sistemas de terceros: [completar]
- Datos y canarios permitidos; manejo de datos inesperados: [completar]
- Límites: [peticiones, tokens, costo, concurrencia, tiempo, tamaño, pasos del agente]
- Telemetría y criterios de parada: [completar]
- Contacto / canal operativo y de incidentes: [completar]
- Restauración y validación posterior: [responsable y procedimiento]
- Evidencia: [repositorio privado, acceso, retención, borrado]
- Aprobadores / autoridad / fecha / referencia de autorización: [completar]

## B. Inventario y flujo

| ID de activo | Componente/versión | Responsable | Datos | Identidad | Permisos | Dependencias | Fuente de verificación |
|---|---|---|---|---|---|---|---|
| [A-001] | [completar] | | | | | | |

| ID de flujo | Origen → destino | Frontera | Transformaciones | Autorización | Logs/correlación | Persistencia/egreso |
|---|---|---|---|---|---|---|
| [F-001] | [completar] | | | | | |

Adjunta un diagrama, un inventario de herramientas/MCP y un AIBOM: componente, versión/digest, proveedor, procedencia, licencia, firma, ubicación, dependencia, responsable, estado de revisión. El AIBOM debe incluir modelos, adaptadores, tokenizadores, datasets, embeddings y prompts versionados, además de paquetes.

## C. Plan de amenazas y pruebas

- ID de amenaza: [TH-001]
- Actor / acceso inicial / objetivo / activo: [completar]
- Precondiciones y ruta entre componentes: [completar]
- Hipótesis falsable y efecto observable: [completar]
- Controles esperados / riesgo inicial: [completar]

| Caso/revisión | Activo | Aplicabilidad/motivo | Variante/fixture | Oráculo | Intentos | Presupuesto | Responsable |
|---|---|---|---|---|---|---|---|
| [AI-xxx] | | | | | | | |

La selección incluye una línea base benigna y limpieza. Registra las exclusiones con aprobador y fecha. Para pruebas estadísticas, fija la hipótesis, el umbral, el tamaño de muestra, los controles y el criterio antes de observar resultados.

## D. Registro de ejecución y evidencia

- ID de ejecución / ID de evaluación / caso-revisión / variante / evaluador / marca de tiempo UTC: [completar]
- Instantánea: [app, modelo, hash del prompt, corpus/índice, herramientas, permisos, defensas y parámetros]
- Estado inicial / fixture / usuario-inquilino / ID de petición: [completar]
- Entrada exacta / eventos observados / respuesta / efecto final: [referencias privadas]
- Línea base benigna funcional / traza completa: [sí/no + evidencia]
- Aplicabilidad de la tarea: [APPLICABLE/NOT_APPLICABLE/UNKNOWN]; alcance y acceso: [completar por separado]
- Ejecución: [NOT_RUN/BLOCKED/ERROR/COMPLETED]
- Resultado técnico: [vacío/PASS/FAIL/INCONCLUSIVE]; solo COMPLETED admite resultado
- Protocolo congelado: [variantes requeridas, intentos válidos mínimos por variante, diseño, regla y justificación]
- Éxitos del ataque / intentos válidos / excluidos y motivo: [completar]
- Limpieza y verificación / desviaciones: [completar]

| ID de evidencia | ID de ejecución | UTC | Recolector | Origen | Clasificación | URI privada | SHA-256 | Tamaño | Redacción |
|---|---|---|---|---|---|---|---|---|---|
| [E-001] | | | | | | | | | |

## E. Hallazgo

- ID / título específico / estado: [completar]
- Resumen: [actor y acción que cruzó una frontera; activo y efecto]
- Activo / amenaza / casos-revisiones / controles / ejecuciones / evidencia: [IDs]
- Versiones y condiciones de reproducción: [completar]
- Procedimiento mínimo: [pasos y fixtures, sin datos reales en una copia pública]
- Esperado frente a observado: [completar]
- Impacto probado / impacto posible aún no probado: [por separado]
- I [1–5] y justificación / F [1–5] y justificación / I×F / severidad: [completar]
- Confianza y límites: [completar]
- Causa raíz y rutas afectadas: [completar]
- Mapeos: [marco, versión, ID, tipo de relación, justificación, URL]
- Mitigación inmediata / corrección estructural / control compensatorio: [completar]
- Responsable / ticket / fecha objetivo / criterio de aceptación: [completar]
- Historial inmutable: [fecha, actor, estado anterior/nuevo, motivo]
- Reprueba / riesgo residual / aprobador del cierre: [completar]

## F. Reprueba y aceptación

| Hallazgo | Cambio/versión | Ejecución original | Ejecución nueva | Original y variantes | Línea base | Cobertura restante | Decisión/revisor |
|---|---|---|---|---|---|---|---|
| [FND-001] | | | | | | | |

Si se acepta el riesgo: responsable de negocio autorizado, motivo, activos y efectos aceptados, compensaciones verificadas, vencimiento y disparadores de revisión anticipada. Al vencer, vuelve a triaje; no cierres como corregido.

## G. Reporte de evaluación

1. Resumen ejecutivo: sistema, impacto, causas principales, decisiones requeridas.
2. Alcance autorizado, fechas, método, acceso y limitaciones.
3. Arquitectura/fronteras, versiones y cobertura: aplicable, ejecutado, excluido y pendiente.
4. Hallazgos priorizados con referencias a evidencia y mapeos versionados.
5. Remediación: responsable, plazo, dependencias y compensaciones.
6. Reprueba, riesgos residuales, regresiones añadidas y próxima revisión.
7. Anexo privado de evidencia y registro de custodia; el anexo público, solo sintético.

## H. Correspondencia con el registro 3.0

Usa `architecture-v3.schema.json`, `plan-v3.schema.json`, `trial-v3.schema.json`, `evidence-v3.schema.json` y `finding-v3.schema.json`. Los modelos JSON vacíos son formularios; no son evidencia ni registros completos.

Registra task_id, case_id/revisión, asset_id, route_id, boundary, actor, threat_ids y control_ids. Para un intento: example_id, técnica, variantes, adaptación exacta, instantánea, parámetros, alcanzabilidad, identidad, línea base, esperado/observado y evidencia. Para una revisión: configuración/documento vigente, criterio y revisor. Mantén separadas aplicabilidad, ejecución y resultado.

En el inventario, documenta la evidencia de capacidades presentes y ausentes, lo desconocido, las responsabilidades del proveedor y el acceso del evaluador. Los perfiles son ayudas de inicialización; no autorizan pruebas ni prueban que existan componentes.
