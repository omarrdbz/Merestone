# Merestone 0.3.0 — Playbook operativo de seguridad para IA

*Sabe dónde está cada frontera.*

[English](README.md) · **Español**

Un *merestone* era la piedra que marcaba dónde terminaba un terreno y empezaba el siguiente. Merestone aplica esa idea a los sistemas de IA: el riesgo vive en las rutas y en las fronteras de confianza que cruzan, no solo en el modelo.

Evaluación modular por arquitectura, activo, identidad y frontera. Incluye el método, fieldcards técnicas, ejemplos, escenarios, planificación y validación de evidencia. El punto de entrada es el **[playbook operativo](playbook/es/start.md)**.

La biblioteca contiene 80 casos (8 revisiones comunes de diseño, 6 revisiones de configuración y 66 del catálogo de IA), 31 controles, 90 técnicas, 134 entradas de ejemplo y 6 escenarios. Todos los ejemplos y recorridos son originales de Merestone y autocontenidos; no se necesita nada externo para ejecutar una evaluación.

1. [Preparar arquitectura, alcance y amenazas](playbook/es/architecture/inventory-and-threats.md).
2. [Seleccionar módulos y seguir el método](playbook/es/start.md).
3. [Consultar fieldcards con procedimiento, evidencia y oráculo](playbook/es/catalog.md).
4. [Aplicar técnicas paso a paso en los recorridos](playbook/es/walkthroughs/).
5. [Registrar hallazgos, corregir y reprobar](playbook/es/method/findings-and-regression.md).

## Qué está en español

- La guía, el método, los módulos, la arquitectura y las plantillas operativas (`playbook/es/`, `templates/es/`).
- Las 80 fieldcards, el catálogo, el índice de técnicas, los recorridos y los escenarios, generados desde `catalog/i18n/es.json` con `python fieldguide.py render --lang es`.
- Los reportes de evaluación: `merestone report --lang es` (Markdown y HTML).

La versión en inglés es la normativa: si una traducción difiere, manda el inglés. Los identificadores (IDs, estados como `APPLICABLE` o `PASS`, capacidades, campos JSON) no se traducen.

**Pendiente:** la CLI guiada (`merestone`) y la documentación técnica de `docs/` siguen en inglés. La interfaz web local tiene modo español (selector **Idioma** o `merestone ui --lang es`), pero los mensajes que vienen de la CLI siguen en inglés. Los esquemas JSON y los mensajes de validación también.

### Inicio rápido (CLI guiada)

La CLI guiada (`merestone`) es la forma principal de hacer una evaluación ([ADR 0001](docs/adr/0001-primary-interface.md), en inglés). `merestone ui` es su complemento visual, y los comandos del motor del final son para mantenimiento y automatización.

```console
merestone demo                                             # ve un FAIL convertirse en PASS en un minuto
merestone new ../assessments/my-eval --profile rag --guided   # espacio de trabajo + 16 preguntas en lenguaje sencillo
merestone new ../assessments/quick --profile rag --quick      # o una revisión rápida de 1-2 días: núcleo común + 5 casos
cd ../assessments/my-eval
merestone setup                                            # permiso, versión, límites, acceso... una pregunta a la vez
merestone route edit ROUTE-1 --actor "..." --path "app -> search -> model -> answer"   # el flujo que evalúas
merestone status                                           # qué falta y el comando exacto para resolverlo
merestone plan                                             # congela el plan
merestone tasks --state todo                               # IDs de tarea legibles como AI-006@ROUTE-1
merestone show AI-006@ROUTE-1                              # fieldcard, protocolo y cómo registrarla
merestone import-scan garak.report.jsonl                   # opcional: resultados de garak/promptfoo como pistas por caso
merestone record AI-006@ROUTE-1 --variant original ...     # la evidencia se copia y se calcula su hash
merestone decide AI-006@ROUTE-1 --reviewer "..." --observations "..." --cleanup-confirmed
merestone report --format html --lang es --open            # tablero visual en español; funciona sin conexión
```

### Interfaz visual (app web local)

```console
merestone ui                                               # abre el navegador en 127.0.0.1; Ctrl+C la detiene
```

El mismo flujo sin la terminal: editor de arquitectura, el plan como lista filtrable con cada fieldcard al lado, formularios de intentos y revisiones donde los archivos de evidencia se sueltan y se les calcula el hash (SHA-256) automáticamente, el código de salida y los pendientes siempre visibles, y exportación del reporte. Se ejecuta solo en este equipo con la biblioteca estándar y no envía nada a la red. Se puede usar en español: elige **Español** en el selector **Idioma** de la barra lateral o arranca con `merestone ui --lang es`; el inglés sigue disponible. Ver la [guía de la UI](docs/UI-GUIDE.md) (en inglés).

**Instala el comando `merestone` una vez** (desde esta carpeta, Python 3.10+; no se descargan dependencias):

```console
python -m pip install -e .
```

Después, `merestone` funciona desde cualquier carpeta. Si pip reporta un error de permisos, instálalo para tu usuario: `python -m pip install --user -e .`; si la carpeta `Scripts` no está en `PATH`, usa `python -m merestone ...`. Guarda los espacios de evaluación **fuera** de esta carpeta: contienen evidencia y nunca deben subirse al repositorio (`merestone new` se niega a crearlos aquí).

### Mantenimiento y automatización (comandos del motor)

`fieldguide.py` es el motor que está debajo de la CLI guiada. Úsalo para validar y generar el catálogo, en scripts y para reproducir una comprobación del plan o un informe sin depender de `merestone`.

```console
python fieldguide.py validate-library
python fieldguide.py init --profile rag --out runs/architecture.json
python fieldguide.py plan --architecture runs/architecture.json --out runs/plan.json
python fieldguide.py check-plan runs/plan.json --manifest runs/plan.json.manifest.json --evidence-root private/evidence
python fieldguide.py render --lang es                      # regenera las vistas en español
```

Un plan nuevo devuelve el código 2 porque sus pruebas están pendientes. Borrar tareas, ocultar fallos o reducir las variantes congeladas no permite aprobarlo. Los perfiles son borradores, no afirmaciones sobre componentes existentes.

La CLI usa solo la biblioteca estándar de Python (3.10+). No ejecuta las entradas de ejemplo ni envía ataques a sistemas externos. Sus comprobaciones no autentican al evaluador ni reemplazan la revisión técnica independiente.

- [Herramientas y contratos](docs/IMPLEMENTATION.md) (en inglés).
- [Verificación y pilotos](docs/VERIFICATION.md) (en inglés).
- [Referencias y mapeos](playbook/es/method/references.md).
- [Mantenimiento y contribuciones](playbook/es/method/maintenance.md).

Terminología: [glosario](playbook/es/method/glossary.md).

## Agradecimiento

La estructura de este marco se inspiró en parte en la ruta AI Red Teamer de HTB Academy. Todo el contenido aquí —método, fieldcards, técnicas, ejemplos y recorridos— es propio de Merestone; no se incluye ni redistribuye texto, prompt ni material de cursos de terceros.

## Licencia

Copyright 2026 omarrdbz. Con licencia [Apache License, Version 2.0](LICENSE); ver [NOTICE](NOTICE).
