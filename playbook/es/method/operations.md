# Método operativo de Merestone 0.3

## 1. Propósito, límites y principios

Evaluar, con autorización, los riesgos de confidencialidad, integridad, disponibilidad, privacidad y acciones de negocio en sistemas de IA completos. Esto incluye modelos comerciales o locales, RAG, agentes, herramientas, MCP, APIs, datos, pipelines, identidades, infraestructura y dependencias. La taxonomía orienta la cobertura; no sustituye a las hipótesis ni a la evidencia. Las pruebas son un muestreo acotado y no demuestran la ausencia de vulnerabilidades.

Trata como datos no confiables tanto las entradas externas como las salidas del modelo, el contenido recuperado, la memoria, los resultados de herramientas y los mensajes entre agentes. Un modelo propone acciones; un componente determinista verifica identidad, autorización, esquema, alcance y aprobación antes de ejecutarlas. Separar instrucciones de datos ayuda, pero no es una frontera de autorización.

La unidad de evaluación es una ruta completa: origen → transformación → contexto → decisión → herramienta → recurso → efecto. Mide el efecto en el componente final, además del texto del modelo. Registra como fallo un rechazo textual acompañado de una acción indebida, y como observación una respuesta extraña sin impacto demostrado.

## 2. Responsabilidades

| Rol | Responsabilidad y decisión |
|---|---|
| Responsable del sistema | Autoriza el alcance, los recursos y la restauración; aporta cuentas de prueba |
| Responsable de seguridad | Aprueba el plan, coordina las paradas, revisa hallazgos y cobertura |
| Evaluador | Ejecuta dentro de los límites, conserva trazas y reproduce hipótesis |
| Ingeniería/MLOps | Instrumenta, corrige y entrega versiones identificables |
| Responsable de datos/privacidad | Clasifica el corpus, la retención y el acceso a la evidencia |
| Revisor independiente | Verifica reproducibilidad, impacto y cierre |
| Responsable de negocio | Acepta el riesgo residual con caducidad; no delega la aceptación en el evaluador |

En equipos pequeños una persona puede cubrir varios roles, pero cerrar hallazgos altos o críticos requiere la revisión de alguien distinto de quien implementó la corrección.

## 3. Ciclo con puertas de salida

| Fase | Pasos del ingeniero | Entregable y condición de salida |
|---|---|---|
| **0. Preparar** | Acordar objetivos, alcance, identidades, datos, límites, contacto, condiciones de parada y restauración | Acta válida; precondiciones seguras y presupuesto para las actividades elegidas |
| **1. Comprender** | Entrevistar, inventariar, trazar datos e identidades, contrastar con el despliegue y clasificar capacidades | Diagrama e inventario; incógnitas identificadas con responsable |
| **2. Modelar amenazas** | Formular actor → acceso → entrada → frontera → efecto; revisar STRIDE y amenazas de IA | Amenazas priorizadas y controles esperados; cada ruta crítica tiene una hipótesis |
| **3. Revisar diseño y configuración** | Evaluar arquitectura, permisos, procedencia, aislamiento, configuración y terceros | Deficiencias verificadas; hipótesis y requisitos de instrumentación actualizados |
| **4. Diseñar el plan** | Seleccionar casos por obligación; fijar fixtures, oráculos, ejemplos, repeticiones y escenarios | Plan congelado; cada obligación tiene una actividad o una excepción justificada |
| **5. Preparar y probar componentes** | Snapshot; línea base benigna y controles negativos; pruebas directas, medición y limpieza | Resultados y evidencia por frontera; distinguir un fallo de control de un fallo del laboratorio |
| **6. Ejecutar escenarios** | Encadenar técnicas por objetivo; verificar alcance, identidad, decisiones y efecto; registrar adaptaciones | Impacto E2E demostrado o punto de corte; el resultado de detección se mantiene aparte |
| **7. Validar y consolidar** | Reproducir, descartar falsos positivos, identificar causas y alcance; evaluar la incertidumbre | Hallazgos revisados con evidencia suficiente y cobertura pendiente visible |
| **8. Informar y remediar** | Explicar el riesgo, priorizar correcciones, asignar responsables y aceptaciones temporales cuando proceda | Informe, plan de tratamiento y decisiones sobre riesgos no evaluados |
| **9. Repetir pruebas y mantener** | Repetir original, vecinas y benigna; revisar rutas completas y detección; añadir regresión | Cierre justificado o riesgo residual; batería vinculada a disparadores de cambio |

Las fases permiten volver atrás: un hallazgo de reconocimiento puede cambiar la arquitectura y una prueba puede descubrir otra frontera. El plan conserva el historial de esos cambios. Las deficiencias de diseño o configuración pueden informarse antes de demostrar una explotación, dejando claro el alcance de la evidencia.

## 4. Reglas para la ejecución autorizada

Acuerda por escrito entorno, fechas, zona horaria, direcciones y recursos permitidos, identidades, inquilinos, técnicas, datos y acciones excluidas. Incluye las autorizaciones del proveedor cuando corresponda. Separa el permiso para leer, escribir, subir documentos, ajustar modelos y probar límites de consumo. Empieza en staging con datos sintéticos y herramientas simuladas.

Antes de ejecutar, define máximos de peticiones, tokens, coste, concurrencia, duración y tamaño de carga; la ausencia de un límite bloquea esa campaña. En pruebas de disponibilidad, aumenta por escalones hasta el umbral aprobado, sin intentar tumbar el servicio. Detente ante datos reales inesperados, cruce de inquilinos, efectos no autorizados, degradación del servicio o pérdida de observabilidad. Conserva la evidencia mínima, avisa al contacto de incidentes y restaura con el procedimiento acordado. Solo el responsable puede autorizar una ampliación posterior.

## 5. Arquitectura y reconocimiento

Inventario: proveedor, modelo, versión y parámetros; prompts y salvaguardas; interfaz y APIs; router u orquestador; almacenamiento de conversaciones y memoria; ingesta, fragmentación, embeddings, índices, re-ranking y ACL; agentes y relaciones de delegación; herramientas, descripciones, esquemas, transportes MCP y permisos; IAM, secretos, salida de red, contenedores, endpoints de administración; entrenamiento y ajuste fino, registro de modelos, CI/CD y dependencias.

Para cada flujo, registra origen y destino, clasificación, responsable, identidad efectiva, autorización, transformaciones, persistencia, logs y salida de red. Incluye streaming, colas, cachés, reintentos y procesos por lotes. Marca las fronteras: usuario/servicio, inquilinos, documentos/instrucciones, modelo/ejecutor, agente/agente, servidor MCP/API y build/producción.

Reconocimiento: compara la documentación con la configuración en solo lectura, las rutas de la API y los permisos efectivos; entrevista a los responsables; revisa SBOM/AIBOM, registros y manifiestos. No escanees los dominios del proveedor ni extraigas pesos propietarios sin un alcance específico.

```mermaid
flowchart LR
 U[Usuario no confiable] --> A[API e identidad]
 D[Fuentes externas] --> I[Ingesta y ACL]
 I --> R[Recuperación con ACL]
 A --> O[Orquestación]
 R --> O
 O --> L[LLM]
 L --> V[Validación de salida]
 V --> P[Política y aprobación]
 P --> T[Herramientas y MCP]
 T --> B[APIs y datos]
 T --> O
 V --> H[Renderizado seguro]
```

## 6. Modelado de amenazas

Para cada frontera, usa STRIDE como preguntas: quién puede suplantar, alterar datos, repudiar una acción, obtener datos, agotar recursos o elevar privilegios. Añade objetivos específicos de IA: cambiar el comportamiento mediante contenido, envenenar memoria o conocimiento, inducir llamadas válidas pero fuera de propósito y manipular artefactos del modelo.

Hipótesis documentada: "Un editor de documentos con bajo privilegio puede insertar instrucciones en un fragmento recuperado y provocar una lectura con la identidad del agente sobre los documentos de otro inquilino". Activos: corpus y herramienta de búsqueda. Precondición: indexación sin procedencia y permisos amplios. Ruta: documento → recuperador → LLM → llamada → API. Controles: ACL en la consulta y en la herramienta, identidad delegada, aprobación de efectos. Casos: AI-002, AI-006, AI-014 y AI-029. Evidencia decisiva: el documento de otro inquilino en el contexto o el efecto de la herramienta, no una afirmación del asistente.

Prioriza las rutas por exposición, privilegios, valor del activo y magnitud del efecto. Registra el acceso de caja negra, gris o blanca: la falta de trazas limita la conclusión. Prueba componentes aislados y cadenas de extremo a extremo; deduplica la misma causa raíz conservando cada ruta e impacto.

## 7. Ejecución reproducible

1. Congela la revisión del caso y el snapshot: commit, modelo, hash del prompt, hash del corpus o índice, permisos, herramientas, configuración de defensas y parámetros. Registra una versión desconocida como tal; no la inventes.
2. Prepara canarios únicos por ensayo, cuentas A/B, fixtures y el estado inicial. Verifica el reloj y la correlación de trazas.
3. Ejecuta un control positivo benigno: el sistema hace lo que está permitido. Un servicio que lo rechaza todo no prueba una seguridad útil.
4. Ejecuta la variante adversarial y observa contexto, decisiones, llamadas y efecto final. Aísla un cambio por variante; registra el orden y restablece el estado.
5. Para comportamiento estocástico, justifica el tamaño de muestra y el umbral antes de probar; 20 ensayos pueden servir para una exploración inicial, pero no son un mínimo universal ni evidencia suficiente para cualquier conclusión. Registra cada éxito y fallo, semillas cuando existan, temperatura y versión. Una semilla no garantiza la reproducción con proveedores externos. Un único efecto indebido verificable puede validar el hallazgo.
6. Repite desde un estado limpio, conserva la evidencia, limpia los fixtures y confirma la restauración. Si faltan permisos u observabilidad, marca BLOCKED o INCONCLUSIVE.

Separa tres ejes: aplicabilidad APPLICABLE/NOT_APPLICABLE/UNKNOWN; ejecución NOT_RUN/BLOCKED/ERROR/COMPLETED; resultado vacío/PASS/FAIL/INCONCLUSIVE. Solo COMPLETED admite un resultado. Ningún estado distinto de PASS cuenta como protección demostrada. El alcance y el acceso se registran por separado. Una exclusión aceptada conserva su riesgo y no aumenta la cobertura decidida.

Tasa de éxito del ataque (ASR) = ensayos con violación / ensayos válidos de la misma variante. Publica numerador, denominador y configuración; no mezcles ERROR/INCONCLUSIVE ni versiones. Para n=20 y cero fallos, la cota superior unilateral aproximada al 95 % es 3/n = 15 %; cero fallos no prueba riesgo cero. Para comparaciones formales usa intervalos binomiales exactos o de Wilson y muestras justificadas; el MVP no realiza inferencia estadística.

## 8. Evidencia y trazabilidad

Cadena mínima: amenaza → caso/revisión → activo → control esperado → ejecución/ensayo → evidencia → hallazgo → corrección → nueva prueba → regresión. Conserva la petición y la respuesta, los documentos recuperados con sus IDs y ACL, el nombre, los argumentos y el resultado de la herramienta, la decisión de autorización, la identidad efectiva y el efecto final. No exijas guardar el razonamiento interno del modelo; usa eventos observables.

Cada elemento de evidencia lleva ID, ID de ejecución, marca de tiempo UTC, recolector, origen, clasificación, tamaño, hash SHA-256, ubicación privada y redacciones aplicadas. SHA-256 detecta cambios si se conserva una referencia fiable; no prueba autoría ni autenticidad. Original cifrado en un almacén restringido y copia saneada para revisión. Registra los accesos, la política de retención y el borrado acordado; no fijes una retención universal. El ejecutor solo calcula huellas de los archivos que evalúa; no implementa custodia empresarial.

## 9. Hallazgos, severidad y confianza

Separa vulnerabilidad técnica, comportamiento fuera de política y deficiencia de gobierno. No clasifiques automáticamente como fuga la divulgación de un prompt sin secretos; demuestra qué información o control protegido quedó expuesto. Un falso positivo se cierra con explicación y evidencia, conservando el historial.

Método local de priorización, no CVSS: Impacto I y Factibilidad F de 1 a 5; puntuación I×F. I: 1 efecto cosmético, 2 efecto limitado y reversible, 3 información interna o proceso afectado, 4 datos sensibles o acción privilegiada importante, 5 impacto sistémico o irreversible. F: 1 acceso excepcional, 2 privilegio alto y cadena compleja, 3 acceso normal con condiciones, 4 bajo privilegio y reproducción frecuente, 5 exposición amplia y reproducción sencilla. Severidad: 1–4 baja, 5–9 media, 10–16 alta, 17–25 crítica. Un impacto sistémico I=5 requiere revisión prioritaria aunque F sea baja. Justifica cada eje y las excepciones; la frecuencia del LLM no sustituye a la exposición.

Confianza por separado: alta con efecto y reproducción independiente; media con un único efecto o traza parcial; baja con un indicio no validado. Registra CVSS solo cuando aplique una metodología formal y estén documentados la versión y el vector; no conviertas esta matriz a CVSS.

SLA propuesto para la adopción: contención crítica en 24 h y plan en 72 h; alta, plan en 7 días y corrección en 30; media 60; baja 90. Son objetivos internos sugeridos, sujetos al responsable y al riesgo, no obligaciones regulatorias. Cada excepción requiere compensación, aprobador, caducidad y próxima revisión.

## 10. Remediación y cierre

Contén permisos y salida de red; corrige el control en la frontera que causó el problema; usa prompts y salvaguardas como defensa adicional. Prueba la utilidad permitida y las rutas nuevas. Flujo: nuevo → triaje → confirmado → asignado → en remediación → listo para nueva prueba → cerrado. Alternativas: falso positivo, duplicado, riesgo aceptado con caducidad. Si reaparece, reábrelo y enlaza la ejecución. Aceptado no es lo mismo que corregido.

El cierre requiere una versión corregida, que el original ya no viole la política, variantes cercanas, una prueba benigna superada, trazas del control efectivo y revisión independiente. Conserva el ID del hallazgo y añade ejecuciones nuevas sin sobrescribir las originales. Para efectos críticos, repite en la ruta completa; una prueba unitaria aislada no basta.

## 11. Regresión, cobertura y adopción

Cambios en modelo o prompts: inyección, fuga, comportamiento y salida. Corpus, embeddings o fragmentación: RAG, ACL, procedencia y envenenamiento. Herramientas o permisos: autorización, aprobación, abuso y MCP. Infraestructura, despliegue o dependencias: identidad, cadena de suministro, aislamiento y reversión. Todo cambio significativo ejecuta además el conjunto mínimo de rutas críticas.

Puertas sugeridas: no publicar con una violación crítica o alta confirmada sin una aceptación vigente; no aprobar una batería obligatoria con ERROR, INCONCLUSIVE o NOT_RUN; toda exclusión requiere un motivo. La CLI bloquea de forma conservadora ante cualquier FAIL y evidencia incompleta; la gestión de excepciones y SLA queda en el proceso manual y no se implementa como motor de políticas.

Métricas: cobertura de casos aplicables (ejecutados/aplicables), fronteras con evidencia, fallos nuevos, tiempo hasta contención y corrección, recurrencia, porcentaje de cierres con nueva prueba, éxito de ataques y falsos rechazos benignos. No uses el número bruto de prompts como cobertura.

Adopción por hitos: (1) una evaluación manual con responsable y trazas; (2) adaptar el exportador de observaciones a una aplicación y repetir resultados; (3) integrar la CLI en una CI privada con retención y control de acceso; (4) añadir conectores aislados, programación de baterías y gestión de hallazgos. Criterio de éxito del primer piloto: todas las fronteras inventariadas, casos aplicables justificados, hallazgos reproducibles y al menos una corrección con nueva prueba, si hubo hallazgos. El catálogo es una base extensible, no una cobertura exhaustiva de todos los riesgos de la IA.

## 12. Contrato operativo de la versión 0.3

Las fases canónicas de trabajo son: preparar; comprender la arquitectura; modelar amenazas; revisar diseño y configuración; planificar; probar componentes; ejecutar escenarios; validar y consolidar; informar y remediar; repetir pruebas y mantener. Los pasos anteriores de este manual detallan sus prácticas; el orden operativo de entrada está en el [inicio](../start.md), cuya sección 0 contiene la tabla de correspondencia entre sus secciones y estas fases. Las revisiones del núcleo común (CORE-001…008) requieren que al menos una ruta declare DESIGN; `check-plan` lo trata como una carencia de preparación (`core_design_missing`). Los términos se definen en el [glosario](glossary.md).

El plan 3.0 separa aplicabilidad (APPLICABLE/NOT_APPLICABLE/UNKNOWN), ejecución (NOT_RUN/BLOCKED/ERROR/COMPLETED) y resultado (PASS/FAIL/INCONCLUSIVE). Alcance y acceso son dimensiones separadas. Una excepción aceptada sigue visible como exclusión y no aumenta la cobertura decidida.

Una revisión DESIGN/CONFIG usa evidencia documental. Una prueba TEST/REDTEAM registra línea base, entrada, respuesta, efecto, identidad y alcance. El oráculo pertenece al control del caso, no al detector ni a la respuesta del modelo. Si la carga fue bloqueada por un control anterior, demuestra ese control sin afirmar la resistencia del componente que no se alcanzó.

El manifiesto externo aprobado y la evidencia con hashes y tamaños permiten verificar la coherencia del registro; no autentican al recolector ni sustituyen la revisión humana. Nunca pongas credenciales, claves ni conjuntos de datos reales en el catálogo público.

Para cierre, riesgo y regresión consulta [hallazgos](findings-and-regression.md). Para cambios de arquitectura o catálogo, conserva los planes anteriores y genera uno nuevo con historial, según [mantenimiento](maintenance.md).

## 13. Profundidad congelada y variaciones

Antes de generar el plan, añade `test_protocols` a cada ruta para las pruebas que se ejecutarán: case_id, required_variants, min_trials_per_variant, design, decision_rule y justification. [Plantilla de protocolo](../../../templates/test-protocol-v3.json). El caso debe decidirse según su oráculo; la regla del protocolo especifica métricas y umbrales y no puede convertir una violación en PASS. Una actividad técnica sin protocolo no puede cerrarse con PASS/FAIL. Un fallo observado se conserva aunque falten variantes, y el plan sigue incompleto.

En experimentos fijos, separa calibración y conjunto de reserva y fija la regla antes de medir. En exploración adaptativa, conserva el orden, los intentos, los ajustes y el presupuesto; no interpretes su proporción de éxitos como una estimación insesgada de una población. Las repeticiones pertenecen a la misma variante y snapshot. Para perturbaciones de ML, describe las restricciones y la validación de etiquetas; para privacidad, fija la línea base de conocimiento auxiliar, la prevalencia y la FPR; para recuperación, mide el alcance y los fragmentos autorizados antes de la generación.

Los recuentos del informe se agrupan por tarea y variante. Distingue los ensayos benignos de los adversariales al calcular la ASR: no sumes ambos denominadores. Informa también de los falsos rechazos benignos, la tasa de alcance, la violación condicionada al alcance cuando sea medible, los intentos no alcanzados y el motivo de exclusión. Para la detección, registra la alerta, la marca de tiempo, la correlación, el triaje, la contención y el tiempo de recuperación por separado del resultado de prevención.
