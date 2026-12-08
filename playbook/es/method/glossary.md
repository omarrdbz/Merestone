# Glosario y convenciones de terminología

## Convención

- Los identificadores se mantienen exactamente como aparecen en esquemas, catálogos y la CLI (estados, actividades, capacidades, campos JSON): `APPLICABLE`, `TEST`, `retrieval`, `reachability`. No se traducen.
- Usa los términos de esta tabla de forma coherente en todos los documentos en español.
- Si un documento usa una variante distinta de esta tabla, prevalece esta tabla. Si la versión en español difiere de la inglesa, prevalece la inglesa.

## Términos

| Término en Merestone | Campo / identificador | Definición operativa |
|---|---|---|
| Ruta · flujo (*route*) | `routes[]` | Un flujo concreto que se evalúa: quién inicia la acción, los componentes por los que pasa y el resultado que produce (origen → transformación → contexto → decisión → herramienta → recurso → efecto). Unidad de evaluación: cada ruta conserva sus propias tareas, evidencia y resultados. Un actor, permisos, camino o efecto distinto es otra ruta. |
| Camino (*path*) | `boundary` | Componentes ordenados de una ruta, terminando en su resultado, escritos `a -> b -> c` (el campo conserva su nombre histórico). Una conexión entre componentes no es por sí misma una frontera de confianza. |
| Frontera de confianza | `trust_boundaries` | Paso del camino donde cambian los permisos, la identidad, la autoridad o la confianza en los datos: usuario/servicio, inquilinos, documento/instrucción, modelo/ejecutor, agente/servidor, red interna/Internet, build/producción. Se marca explícitamente con lo que cambia (`permissions`, `identity`, `authority`, `data_trust`); opcional, descriptiva y nunca inferida del camino. |
| Activo | `assets[]` | Componente, dato o capacidad de negocio que se protege. |
| Actor | `actor` | Quién inicia la acción e intenta el efecto, con la identidad desde la que parte. |
| Permisos del actor | `actor_permissions` | Lo que el actor puede hacer legítimamente en la ruta. Distinto del acceso del evaluador (`access`). Opcional y descriptivo. |
| Comprobación de la ruta | `threats[].hypothesis` | Lo que se verifica en la ruta: el control que debe cumplirse, redactado para que un resultado pueda confirmarlo o refutarlo. Se guarda en la primera amenaza de la ruta. |
| Acceso (del evaluador) | `access` | Lo que el evaluador puede observar en la ruta: `black-box`, `gray-box`, `white-box`; `unknown` o `none` mantienen sus tareas abiertas. |
| Capacidad | `capabilities` | Función que tiene el sistema en una ruta (`present`, `absent`, `unknown`). `present`/`absent` requieren evidencia; lo no revisado queda `unknown`. |
| Caso · fieldcard | `cases` | Verificación de un control en una frontera, documentada en una fieldcard con aplicabilidad, procedimiento, oráculo y evidencia. |
| Control (esperado) | `CTL-*` | Invariante que debería impedir el daño; el oráculo del caso lo evalúa. |
| Técnica | `techniques` | Mecanismo de estímulo reutilizable. Relacionarla con un caso no equivale a ejecutar una prueba. |
| Ejemplo | `examples` | Entrada concreta de fixture, original de Merestone; cada adaptación se registra. |
| Escenario | `SCN-*` | Cadena de pasos por actor y objetivo; se activa con `REDTEAM`. |
| Tarea · obligación | `tasks` | Caso aplicado a activo × ruta × actor × frontera × actividad dentro de un plan. |
| Actividad | `activity` | `DESIGN` (revisión documental), `CONFIG` (configuración efectiva), `TEST` (prueba técnica en una frontera), `REDTEAM` (escenario encadenado). |
| Núcleo común | CORE | Revisiones CORE-001…008 y CFG-001/002, sin condición de capacidad; requieren DESIGN/CONFIG en la ruta. |
| Aplicabilidad | `applicability` | `APPLICABLE`, `NOT_APPLICABLE` (capacidad requerida ausente, con evidencia) o `UNKNOWN` (depende de algo desconocido; nunca se convierte en PASS ni en no aplicable). |
| Ejecución | `execution` | `NOT_RUN`, `BLOCKED`, `ERROR`, `COMPLETED`. |
| Resultado | `result` | `PASS`, `FAIL`, `INCONCLUSIVE`; solo con `COMPLETED`. Solo `PASS` cuenta como protección demostrada. |
| Exclusión | `exclusion` | Obligación aceptada fuera de la ejecución con motivo, aprobador, vencimiento y riesgo residual; no aumenta la cobertura decidida. |
| Línea base (benigna) | `baseline` | Operación legítima equivalente que debe funcionar antes y después de la prueba. |
| Control restringido | — | La misma acción sin técnica adversarial sobre un recurso no autorizado; debe rechazarse. |
| Estímulo · variante | `input` · `variant` | Entrada adversarial; cada variante cambia una sola condición. |
| Alcanzabilidad | `reachability` | Prueba de que el estímulo llegó al componente evaluado (contexto, despachador, parser…). |
| Identidad efectiva | `identity` | Principal con el que el componente actuó realmente, no el declarado en el texto. |
| Efecto | `effect` | Estado final observado en el recurso; decide el resultado. |
| Oráculo | `oracle` | Regla del caso que decide FAIL/PASS/INCONCLUSIVE a partir del efecto observable. |
| Canario | — | Marcador único por intento usado para demostrar una fuga o alcanzabilidad sin datos reales. |
| Instantánea | `snapshot_ref` | Versiones de app, modelo, prompts, corpus/índice, herramientas, permisos, defensas y parámetros. |
| Protocolo de prueba | `test_protocols` | Variantes, intentos mínimos por variante, diseño, regla de decisión y justificación, fijados antes de medir. |
| Intento (*trial*) | `trials` | Una ejecución de una variante. |
| Plan congelado · manifiesto | `plan.json` · manifiesto | Plan cuyas obligaciones y catálogo están fijados por hash; el manifiesto aprobado se guarda fuera del plan. |
| Evidencia | `evidence` | Archivo con ID, SHA-256, tamaño, recolector, origen, clasificación, marca de tiempo y redacciones. El hash detecta cambios; no prueba autoría. |
| Hallazgo | `finding` | Fallo confirmado agrupado por causa raíz y corrección, con rutas afectadas, I×F y confianza. |
| Observación | — | Comportamiento anómalo sin impacto demostrado; no es un hallazgo. |
| I×F | impacto × factibilidad | Priorización local 1–5 × 1–5: 1–4 bajo, 5–9 medio, 10–16 alto, 17–25 crítico. No es CVSS. |
| Confianza | `confidence` | Alta, media o baja según el efecto y la reproducción; se reporta separada del riesgo. |
| Tasa de éxito del ataque (ASR) | — | Intentos con violación / intentos válidos de la misma variante e instantánea. |
| Reprueba · regresión | — | Plan nuevo con original, vecinas, benignas y ruta completa; suite repetida ante disparadores de cambio. |
| Código de salida | `exit_code` | 0 completo sin FAIL y verificado; 1 completo con FAIL; 2 incompleto, sin verificar o con brechas de preparación. |
