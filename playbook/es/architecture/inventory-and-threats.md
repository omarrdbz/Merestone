# Inventario, capacidades y amenazas

## Construir el modelo del sistema

1. Registra tareas legítimas, usuarios, activos protegidos y efectos de negocio. Ejemplos: leer los propios pedidos, resumir documentos autorizados, crear borradores sin enviarlos, clasificar transacciones sin cambiar sus etiquetas de entrenamiento.
2. Inventaría modelo/proveedor/versión, parámetros, prompts, guardrails, orquestación, APIs, identidad, herramientas, MCP, consumidores, datos y dependencias. Incluye solo los componentes presentes; anota lo desconocido.
3. Traza origen → transformación → contexto/inferencia → decisión → ejecutor → recurso → efecto. Añade caché, memoria, colas, streaming, reintentos y tareas diferidas donde existan.
4. Para cada flujo, identifica el principal autenticado, la identidad efectiva, los permisos, la clasificación de datos, la autoridad, la persistencia, el egreso, el responsable y la observabilidad.
5. Contrasta con despliegue/configuración/trazas. La autodescripción del modelo es una pista, no una fuente fiable de inventario.

## Capacidades y rutas

La lista disponible está en `catalog/capabilities.json`. La plantilla mantiene UNKNOWN para la información aún no confirmada. PRESENT y ABSENT requieren una referencia de evidencia. El alcance y el acceso se registran por separado: `in_scope/out_of_scope` y `black-box/gray-box/white-box/none/unknown`.

Una ruta es un flujo concreto: quién inicia la acción (`actor`) y qué puede hacer ese actor (`actor_permissions`), los componentes por los que pasa la petición en orden, terminando en el resultado (`boundary`), y qué se comprueba en ella (la amenaza de la ruta). Si dos herramientas usan permisos distintos, crea dos rutas. Si la misma herramienta se prueba directamente y a través de un LLM con supuestos distintos, documenta rutas o variantes separadas. Crea otra ruta cuando cambian el actor, sus permisos, el camino o el efecto; otra redacción de la misma petición es una variante, no una ruta. La memoria activa sus pruebas sin requerir un bucle de agente. Un servidor MCP stdio no hereda OAuth HTTP, RAG ni generación de lenguaje.

Marca las fronteras de confianza explícitamente (`trust_boundaries`): solo los pasos donde cambian permisos, identidad, autoridad o confianza en los datos, cada uno con lo que cambia y una nota breve. No toda conexión entre componentes es una frontera de confianza, y nombrar un componente en el camino no declara una capacidad: las capacidades conservan su propio estado y evidencia. Estos campos descriptivos no añaden ni quitan obligaciones; las capacidades y actividades sí.

La condición de un caso es un OR entre alternativas y un AND dentro de cada alternativa. Una capacidad omitida queda desconocida. Ningún caso que dependa de una capacidad desconocida se marca no aplicable. El plan conserva todas las decisiones para que las exclusiones puedan auditarse.

## Formular amenazas

Para cada frontera escribe: «El actor A, con acceso B y control sobre C, puede causar el efecto D sobre el activo E cruzando la frontera F». Adjunta la tarea legítima, precondiciones, control esperado, impacto, supuestos y evidencia decisiva.

Usa STRIDE para preguntar por suplantación, manipulación, repudio, divulgación, agotamiento y elevación. Añade objetivos específicos de IA: cambio de instrucciones a través de datos externos, envenenamiento persistente, expansión del propósito, manipulación de modelo/datos y extracción de información/comportamiento.

Ejemplo RAG: editor de una fuente pública → documento indexado → contexto del usuario A → herramienta con identidad de servicio → pedidos de B. Desglósalo en hipótesis de recuperación, inyección, autorización y salida. No atribuyas toda la cadena al LLM si el backend admite a B directamente.

## Seleccionar y priorizar

El catálogo se activa por capacidades; el ingeniero prioriza por exposición, privilegio, valor del recurso, persistencia e impacto. Los casos básicos no se sustituyen por reconocimiento. La relación de una técnica con un caso guía la ejecución; solo los resultados de tareas con evidencia aumentan la cobertura.

Antes de congelar, comprueba que cada ruta crítica tenga amenazas y actividades suficientes. Si falta un caso, añádelo con un control/oráculo explícito y una revisión nueva del catálogo. Cada exclusión conserva su motivo, aprobador, vencimiento y riesgo residual. No borres filas para producir un reporte sin pendientes.

## Profundidad y responsabilidad compartida

Un alcance black-box puede demostrar una fuga textual o un efecto externo, pero no puede probar la ausencia de fragmentos indebidos en el contexto. Registra esa limitación. Para un proveedor SaaS, distingue las obligaciones del integrador, los compromisos documentados del proveedor y los aspectos no observables. No marques PASS los controles internos del proveedor con base en una afirmación comercial.

La instantánea incluye la app, el modelo disponible, prompts, corpus/índice, herramientas, permisos, guardrails y parámetros. Si la versión del proveedor no es inmutable, registra la identificación disponible y la fecha, y limita las comparaciones.
