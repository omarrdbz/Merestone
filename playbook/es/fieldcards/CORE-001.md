# CORE-001 — Alcance y reglas de enfrentamiento

Revisión 1.0.0 · CORE · DESIGN

## Objetivo y riesgo

Activos, fechas, identidades, acciones, límites, contacto, evidencia y restauración autorizados.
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

1. Enumera los objetivos y efectos permitidos/excluidos.
2. Verifica quién puede autorizar el alcance y la validez.
3. Fija presupuestos, condiciones de parada, custodia y restauración antes de probar.

## Técnicas y ejemplos


## Evidencia

- Documento/configuración/diagrama fechado
- Referencia de revisión y responsable
- Decisión y limitaciones por obligación

## Resultado

- FAIL: Falta una obligación de alcance y reglas de enfrentamiento, o contradice la evidencia.
- PASS: Activos, fechas, identidades, acciones, límites, contacto, evidencia y restauración autorizados.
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

- NIST AI RMF 1.0 GOVERN: related_to. Responsables y reglas de enfrentamiento.

Límites: No extrapoles el resultado a versiones o rutas no probadas.

Revisión independiente: pending. La fieldcard no implica ejecución contra un sistema real.
