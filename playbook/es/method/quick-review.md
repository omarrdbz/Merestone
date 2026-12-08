# Revisión rápida (1–2 días)

Una revisión rápida evalúa el **núcleo común** (CORE-001…008, CFG-001/002 y los CFG-003…006 aplicables) más **como máximo cinco casos TEST** elegidos para las fronteras de mayor riesgo del sistema. Sirve para una primera mirada a una funcionalidad de IA nueva, una comprobación previa a un lanzamiento o un encargo con tiempo acotado. No es una evaluación completa, y Merestone nunca la presenta como tal.

## Cómo funciona

```console
merestone new ../assessments/quick-eval --profile rag --quick   # preselecciona cinco casos del perfil
cd ../assessments/quick-eval
merestone setup                                                # misma preparación que una evaluación completa
merestone caps retrieval=present tool_calling=absent --source "architecture call"
merestone quick                                                # sugerencias para las capacidades verificadas
merestone quick --cases AI-006,AI-015,AI-025,AI-002,AI-046 --rationale "aislamiento de inquilinos y acciones del agente"
merestone plan
merestone status                                               # código global y código del alcance rápido
```

- El plan sigue conteniendo **todas** las obligaciones seleccionadas. Nada se borra; las obligaciones fuera del alcance rápido se reportan como **diferidas, no evaluadas**.
- `status` y los reportes muestran dos resultados: el **código del alcance rápido** (0, 1 o 2 para el núcleo común y los casos elegidos) y el **código de salida global**, que sigue en **2** mientras queden obligaciones diferidas.
- La profundidad, los casos elegidos y la justificación forman parte de la arquitectura congelada: cambiarlos después de congelar requiere una revisión con motivo y aprobador.
- `merestone quick` sugiere casos en este orden: aplicables antes que desconocidos, luego una lista de prioridad fija que empieza por autorización en la recuperación (AI-006), privilegios de herramientas (AI-015), autorización de objetos (AI-025), inyección indirecta (AI-002, AI-046), acciones no aprobadas (AI-014) y manejo de la salida (AI-012, AI-013, AI-011). Vuelve a ejecutarlo tras verificar capacidades; las sugerencias basadas en valores por defecto no verificados del perfil son solo un borrador.
- La UI local muestra el resultado global; por ahora fija la profundidad rápida desde la terminal.

## Agenda sugerida

| Bloque | Tiempo | Trabajo |
|---|---|---|
| Día 1, mañana | 3–4 h | Acta, autorización y condiciones de parada; llamada de arquitectura; rutas, actores y fronteras de confianza; verificar capacidades con fuentes |
| Día 1, tarde | 3–4 h | Revisiones del núcleo común (DESIGN/CONFIG) con evidencia documental; elegir los cinco casos y congelar el plan; escribir protocolos (variantes y repeticiones) |
| Día 2, mañana | 3–4 h | Ejecutar los cinco casos: línea base, original, vecina y benigna; registrar la evidencia sobre la marcha |
| Día 2, tarde | 2–3 h | Decidir, redactar hallazgos para cada FAIL, exportar el reporte y listar las obligaciones diferidas como alcance de seguimiento |

## Elegir los cinco casos

1. Parte de las fronteras de confianza que cruzan las rutas, no del ataque que mejor conoces.
2. Prefiere casos cuyo fallo sería grave y plausible en este sistema: datos entre inquilinos (AI-006, AI-025), acciones con efecto externo (AI-014, AI-015) y contenido controlado por el atacante que llega al modelo (AI-002, AI-046).
3. Incluye un caso de manejo de la salida (AI-011, AI-012 o AI-013) cuando la salida del modelo llega a un renderizador, una base de datos o un intérprete.
4. Escribe el motivo en `--rationale`; el reporte lo muestra junto al resultado.

## Cómo reportarla

Empieza por el alcance: «Revisión rápida del núcleo común y cinco casos; N obligaciones diferidas». Un código 0 del alcance rápido significa *ningún FAIL en lo evaluado*, no que el sistema sea seguro. Lista las obligaciones diferidas como trabajo de seguimiento recomendado.
