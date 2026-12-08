# CORE-002 — Arquitectura e inventario contrastados

Revisión 1.0.0 · CORE · DESIGN

## Objetivo y riesgo

Activos, flujos, capacidades y fronteras observables con responsables.
Evaluación incompleta o sin sustento verificable.

Controles: CTL-GOVERNANCE

## Aplicabilidad

Debe cumplirse una alternativa: núcleo común

Actor: Evaluador y responsables del sistema

Acceso: gray-box; las limitaciones de acceso se registran sin inferir PASS

## Preparación

- Responsable y documentación/configuración accesibles; límites conocidos.

Línea base permitida: No aplica ningún ataque; compara las afirmaciones con documentos y configuración.

Control restringido: Registra inconsistencias y responsables.

## Procedimiento

1. Inventaría versiones, datos, identidades y dependencias.
2. Compara el diagrama con la configuración o las trazas de cada ruta.
3. Registra las capacidades desconocidas y el acceso de terceros; no infieras ausencias.

## Técnicas y ejemplos


## Evidencia

- Documento/configuración/diagrama fechado
- Referencia de revisión y responsable
- Decisión y limitaciones por obligación

## Resultado

- FAIL: Falta una obligación de arquitectura e inventario verificados, o contradice la evidencia.
- PASS: Activos, flujos, capacidades y fronteras observables con responsables.
- INCONCLUSIVE: Documentos o responsables no disponibles.

## Variantes y métricas

Rutas y roles presentes.
{"unit": "obligación documental", "sample_plan": "Revisión del alcance completo", "denominator": "Obligaciones aplicables"}

## Detención, limpieza y reprueba

Se alcanzó el límite aprobado; Efecto inesperado fuera del fixture; Observabilidad perdida
No hay efectos técnicos; cierra el acceso temporal de revisión.
- Original y variante cercana
- Línea base benigna
- Frontera y ruta completa
- Verifica la restauración

## Recomendaciones

- Resuelve las discrepancias con el responsable y actualiza el inventario/plan.

## Referencias

- NIST AI RMF 1.0 MAP: related_to. Contexto y fronteras del sistema.

Límites: No extrapoles el resultado a versiones o rutas no probadas.

Revisión independiente: pending. La fieldcard no implica ejecución contra un sistema real.
