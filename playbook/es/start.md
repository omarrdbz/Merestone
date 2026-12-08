# Merestone 0.3 — Playbook operativo

Este es el punto de entrada para evaluar un sistema de IA. La unidad de trabajo es un caso aplicado a un activo, un actor, una frontera y una ruta. El catálogo contiene revisiones de diseño, revisiones de configuración, pruebas técnicas y escenarios; el plan se deriva de las capacidades verificadas.

> Versión en español. Los identificadores (estados, actividades, capacidades, campos JSON y comandos) se mantienen en inglés porque son los que usan la herramienta y los esquemas. La [versión en inglés](../start.md) es la de referencia si hay discrepancias.

## 0. Cómo usar esta guía junto con el método

Esta guía es el punto de entrada; el [método completo](method/operations.md) define el ciclo canónico de diez fases (0–9). Las secciones de esta página recorren ese ciclo así:

| Sección de esta guía | Fases del método | Etapa |
|---|---|---|
| 1. Preparar una evaluación | 0 Preparar · 1 Comprender · 2 Modelar amenazas | Preparar y comprender |
| 2. Generar y revisar el plan | 4 Planificar (congelar plan y protocolos) | Modelar y planificar |
| 3. Ejecutar actividades — DESIGN/CONFIG | 3 Revisar diseño y configuración | Modelar y planificar |
| 3. Ejecutar actividades — TEST/REDTEAM | 5 Probar componentes · 6 Ejecutar escenarios | Ejecutar |
| 4. Registrar y validar evidencia | 5–7 (registro continuo) · 7 Validar | Ejecutar / Consolidar |
| 5. Consolidar, corregir y repetir pruebas | 7 Validar · 8 Informar y remediar · 9 Repetir pruebas y mantener | Consolidar y cerrar |

La fase 3 (revisión de diseño y configuración) puede empezar antes de congelar el plan con la documentación disponible, pero sus tareas DESIGN/CONFIG forman parte del plan y se registran y deciden como las demás. Las fases permiten volver atrás: una prueba puede revelar una nueva frontera y obligar a volver a la fase 1 con una revisión del plan. La terminología está fijada en el [glosario](method/glossary.md).

## 1. Preparar una evaluación

1. Completa el [acta y las plantillas](../../templates/es/operational.md): objetivos, fechas, activos, identidades, permisos, límites, contacto, condiciones de parada, evidencia y restauración.
2. Construye el [inventario y el modelo de amenazas](architecture/inventory-and-threats.md). Usa `present`, `absent` o `unknown` para cada capacidad y aporta evidencia. No tener acceso no equivale a la ausencia del componente.
3. Consulta el [método completo](method/operations.md), en especial línea base, resultado, evidencia, severidad y cierre.
4. Para una primera revisión acotada (1–2 días), usa una [revisión rápida](method/quick-review.md): el núcleo común más un máximo de cinco casos TEST, con el resto de obligaciones visibles como diferidas.
5. Elige módulos según las capacidades reales: [LLM](modules/LLM.md), [RAG](modules/RAG.md), [herramientas](modules/TOOLS.md), [agentes/memoria](modules/AGENT.md), [MCP](modules/MCP.md), [consumidores](modules/OUTPUT.md), [datos](modules/ML-DATA.md), [modelos](modules/MODEL.md), [plataforma](modules/PLATFORM.md), [multimodal](modules/MULTIMODAL.md).

**Núcleo común.** Las revisiones CORE-001…008 (DESIGN) y CFG-001/002 (CONFIG) no dependen de capacidades: se generan en cada ruta que declara DESIGN o CONFIG en `activity_types`. Incluir DESIGN en al menos una ruta es obligatorio (sin ello `check-plan` registra `core_design_missing` y nunca devuelve 0 ni 1); incluye CONFIG cuando haya configuración desplegada. El módulo CORE también contiene revisiones CONFIG condicionales (CFG-003…006) y casos transversales activados por capacidad (AI-004, AI-050, AI-054, AI-061); consulta el [catálogo](catalog.md).

No se supone que RAG incluya herramientas, que un agente use SQL ni que MCP tenga un LLM en el alcance. Los perfiles de ejemplo son borradores de inventario, con las capacidades no revisadas como UNKNOWN.

## 2. Generar y revisar el plan

La CLI guiada (`merestone`) es la forma principal de hacer estos pasos; consulta el [README](../../README.es.md). Este recorrido usa los comandos del motor (`fieldguide.py`) que están debajo, porque muestran cada paso del método; úsalos para automatizar y para reproducir resultados de forma independiente. Desde la carpeta del framework, con Python 3.10 o posterior:

```console
python fieldguide.py init --profile rag --out runs/architecture.json
```

Completa ese archivo con activos y rutas reales. Cada ruta contiene el activo, el actor, el camino (`boundary`), el acceso, el alcance, las amenazas, las capacidades y las actividades, y opcionalmente los permisos del actor (`actor_permissions`) y las fronteras de confianza marcadas en el camino (`trust_boundaries`). Añade rutas para distintos inquilinos, herramientas, transportes o consumidores que cambien la hipótesis. `merestone route` lista, añade y edita rutas sin editar JSON. Registra evidencia de cada capacidad declarada presente o ausente. Completa la autorización, el snapshot, los límites y la revisión del inventario. Añade `test_protocols` para cada caso que se vaya a ejecutar: variantes, ensayos mínimos por variante, diseño, regla y justificación. Usa [esta plantilla](../../templates/test-protocol-v3.json). La ausencia de un protocolo no elimina la obligación, pero impide decidirla como PASS/FAIL.

```console
python fieldguide.py plan --architecture runs/architecture.json --out runs/plan.json
```

También se crea `runs/plan.json.manifest.json`. Guarda el manifiesto aprobado en otra ubicación controlada. El plan incluye las obligaciones no aplicables y desconocidas para explicar su selección; las desconocidas no pueden convertirse en PASS. Borrar tareas, modificar activos o cambiar el catálogo invalida el plan.

Para una guía legible con procedimientos y ejemplos, usa `--format md --out runs/plan.md`. El JSON es el registro verificable; el Markdown es una vista de trabajo. Los resultados se informan desde el registro JSON sin inventar ejecuciones.

## 3. Ejecutar actividades

**DESIGN:** compara requisitos, arquitectura y responsabilidades. Guarda la evidencia documental y la decisión. **CONFIG:** comprueba la configuración efectiva y vigente. Ambas pueden concluir con deficiencias verificadas sin afirmar una explotación.

**TEST:** ejecuta línea base, estímulo, comprobación de alcance, identidad, decisión y efecto. Usa las [fieldcards](catalog.md), sus técnicas y variantes; registra los ensayos con [la plantilla](../../templates/trial-v3.json). La misma técnica puede aparecer en varias tareas porque se verifica en fronteras distintas.

La [biblioteca de técnicas](techniques.md) permite localizar mecanismos y sus casos asociados. Las actividades comunes están en las fieldcards CORE; antes de declarar ausente una capacidad, resuelve su reconocimiento en CORE-002 o registra la incertidumbre. Una tarea UNKNOWN no se descarta por falta de acceso.

**REDTEAM:** selecciona [escenarios](scenarios/README.md) por actor y objetivo. Añade `REDTEAM` a las actividades de las rutas correspondientes antes de congelar el plan. No añadas privilegios incompatibles entre pasos ni trates una simulación de salida como una explotación de extremo a extremo.

Consulta los [walkthroughs de técnicas](walkthroughs/) de cada técnica. Registra los cambios de idioma, tarea, datos y destinatario como una adaptación.

Si usas escáneres automáticos (garak, promptfoo), `merestone import-scan` convierte sus informes en pistas por caso, sin registrar ni decidir nada: consulta [importadores de escáneres](../../docs/SCANNERS.md) (en inglés).

## 4. Registrar y validar evidencia

Guarda los archivos en el almacén privado. Cada registro incluye ID, ruta relativa, SHA-256, tamaño, recolector, origen, clasificación, fecha y hora, redacciones y tipo. Una prueba técnica decidida necesita evidencia de línea base, entrada, respuesta, efecto, identidad y alcance. Una revisión necesita evidencia de tipo `review`; no se inventan ensayos para completarla.

```console
python fieldguide.py check-plan runs/plan.json --manifest runs/plan.json.manifest.json --evidence-root private/evidence
python fieldguide.py report runs/plan.json --manifest runs/plan.json.manifest.json --evidence-root private/evidence --out runs/report.md
```

En un espacio de trabajo de la CLI guiada, la misma comprobación y el informe son `merestone status` y `merestone report` (añade `--lang es` para el informe en español). Para quien no usa la terminal, `merestone report --format html` genera un panel autocontenido y de solo lectura (`--layout document` para una versión lineal e imprimible); `--format both` genera Markdown y HTML a la vez. `merestone ui` abre el mismo flujo como interfaz web local (editor de arquitectura, tablero del plan, registro de ensayos con evidencia arrastrada y exportación del informe) que solo se ejecuta en tu equipo; elige **Español** en el selector **Idioma** o arranca con `merestone ui --lang es`.

En la interfaz, guarda las ediciones de ruta, preparación y protocolos antes de congelar; los campos de una ruta se guardan juntos en una sola escritura. Las respuestas de capacidades se guardan al momento. Los cambios de alcance afectan a un plan congelado solo tras una revisión; marcar una ruta fuera de alcance no cuenta como superar sus tareas. Consulta la [guía de la interfaz](../../docs/UI-GUIDE.md) (en inglés).

Código 0: obligaciones seleccionadas resueltas sin FAIL y referencias verificadas. Código 1: hay FAIL y nada pendiente. Código 2: falta preparación, evidencia o verificación, hay pendientes o exclusiones, o el registro es incoherente. Un código 0 no certifica el sistema: depende del alcance, del catálogo congelado y del juicio técnico. Sin un manifiesto externo o un almacén verificable no se emite un cierre en verde.

## 5. Consolidar, corregir y repetir pruebas

Usa la [plantilla de hallazgo](../../templates/finding-v3.json) y el [contrato de seguimiento](method/findings-and-regression.md). Separa impacto demostrado, impacto potencial y confianza. Deduplica por causa y corrección, conservando las rutas; varios fallos de control en una cadena pueden requerir hallazgos separados.

Repetir pruebas genera un plan nuevo y evidencia nueva; los resultados anteriores se mantienen intactos. Repite el original, las variantes cercanas, la operación benigna y la ruta completa. La aceptación de un riesgo conserva su responsable, su compensación y su caducidad, y no se presenta como una corrección.

## 6. Material y mantenimiento

- [Glosario y convenciones terminológicas](method/glossary.md).
- [Arquitectura del contenido y contribuciones](method/maintenance.md).
- [Ejecución, importación y limitaciones de las herramientas](../../docs/IMPLEMENTATION.md) (en inglés).
- [Referencias versionadas](method/references.md).
- [Estado de la verificación](../../docs/VERIFICATION.md) (en inglés).
