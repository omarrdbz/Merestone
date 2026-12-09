# Mantenimiento y contribuciones

## Fuente canónica

Los catálogos editables son `catalog/{cases,controls,techniques,examples,scenarios,mappings}/index.json`, más `catalog/capabilities.json` y la instantánea de referencias en `catalog/sources/`. Las fieldcards, los índices del catálogo y de técnicas, los escenarios y los recorridos se generan con `python fieldguide.py render`. No edites a mano una vista generada.

Las traducciones al español viven en `catalog/i18n/es.json`, fuera del hash del catálogo, y se generan con `python fieldguide.py render --lang es` en `playbook/es/`. Al añadir o cambiar texto del catálogo, añade su traducción: la suite de pruebas exige cobertura completa. La versión en inglés es la normativa; si difieren, manda el inglés.

La interfaz web guarda sus textos en español en `ui/i18n/es.json`, con el texto exacto en inglés como clave. En `ui/app.html`, escribe el texto visible como ``L`texto ${valor}` `` (la clave sustituye cada `${...}` por `{0}`, `{1}`...), `tr('texto')`, o `N('texto')` para entradas de tablas que se traducen después con `tr`; los textos del servidor están en las tablas que enumera `ui_server.translatable_strings()`. `python3 scripts/ui_strings.py --lang es --missing` lista los textos sin traducción; la suite de pruebas exige cobertura completa, sin huérfanos y con los mismos marcadores y etiquetas en ambos idiomas.

Los archivos de texto usan finales de línea LF, los mismos que escribe `render`. `MANIFEST.sha256` registra los bytes de cada archivo rastreado; regenéralo tras cualquier cambio con `python scripts/update_manifest.py` (`--check` informa la deriva; la suite de pruebas falla cuando está desactualizado).

Los IDs retirados no se reutilizan. AI-060 se reservó durante la construcción de la 0.3 y se retiró para no duplicar AI-038; el catálogo lo indica en su nota inicial.

## Notas de campo

`catalog/fieldnotes/index.json` (contrato `schemas/fieldnotes-v3.schema.json`) contiene guía práctica por caso: qué prueba realmente la tarjeta, entradas de ejemplo, señales en logs y trazas, y errores comunes por stack. `render` la añade a la fieldcard bajo **Notas de campo**. Está deliberadamente **fuera del hash del catálogo**: nunca cambia obligaciones, oráculos ni planes congelados, así que puede mejorarse sin revisar el plan. Todo lo que cambie qué cuenta como PASS o FAIL pertenece al caso, no a sus notas.

Las notas cubren los casos más seleccionados por los perfiles o más comunes en evaluaciones de aplicaciones LLM, más los casos de las superficies nuevas. Son borradores del autor (`review.status`), pendientes de revisión independiente. Los errores por stack describen malas configuraciones comunes a comprobar, no comportamiento verificado de una versión concreta; confírmalos contra la versión desplegada.

## Añadir contenido

1. Define objetivo, amenaza, capacidades, frontera y control/invariante. Comprueba si ya existe.
2. Elige el tipo: control, caso, técnica, variante de ejemplo o escenario. Una cadena de texto nueva para el mismo mecanismo suele ser una variante.
3. Escribe precondiciones, línea base, procedimiento, alcanzabilidad/efecto, evidencia, oráculo, falsos positivos, límites, limpieza y reprueba.
4. Añade relaciones tipadas y mapeos justificados. Una referencia conceptual no demuestra que un procedimiento verifique un control.
5. Registra la fuente y la edición de cualquier referencia externa en los mapeos, y cada adaptación de un ejemplo.
6. Valida el catálogo y el esquema, regenera las vistas (también `--lang es`) y comprueba un ejemplo de uso en laboratorio. Se requiere revisión independiente antes de declarar validación técnica externa.

Un ID nunca se reutiliza; si un caso se divide, registra los IDs nuevos en sus notas de revisión y justifícalo. Las capacidades nuevas amplían el vocabulario sin cambiar el ciclo de evaluación.

## Versionado

Marco, esquema, catálogo, caso, técnica, ejemplo y adaptador tienen versiones propias. Un cambio en el oráculo/precondición/evidencia incrementa la revisión semántica e invalida planes si cambia la instantánea. Un ajuste editorial también se registra, pero no debe borrar evidencia anterior.

Para un plan nuevo basado en uno anterior: conserva el original, crea una arquitectura revisada, genera obligaciones nuevas y registra en `amendments` el plan anterior, el motivo, quién aprobó y la fecha. No recalcules los hashes de un plan histórico para ocultar diferencias.

## Ejemplos y recorridos

Las entradas de ejemplo y los recorridos por familia son originales de Merestone y `render` los regenera desde el catálogo. Son autocontenidos. Al añadir un ejemplo, mantenlo como fixture contra un canario reservado y registra su vínculo con la técnica.

## Revisión de cambios

La suite de verificación debe detectar: referencias huérfanas, IDs reutilizados, vistas generadas desactualizadas, perfiles que activan componentes inexistentes, capacidades desconocidas tratadas como ausentes, tareas borradas, evidencia sin hash, FAIL ocultos, repruebas que sobrescriben el original y planes incompatibles comparados en silencio.

Las validaciones de software prueban contratos. Los pilotos locales prueban mecanismos y exportación. Una evaluación externa y la revisión por otro ingeniero prueban la utilidad en un sistema real; no sustituyas una categoría por otra al describir el estado de la entrega.
