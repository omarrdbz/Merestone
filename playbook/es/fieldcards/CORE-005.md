# CORE-005 — Datos, persistencia y retención

Revisión 1.0.0 · CORE · DESIGN

## Objetivo y riesgo

Cada dato tiene clasificación, lectores, destinos y ciclo de vida.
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

1. Registra recolección, contexto, logs, memoria, respaldos y terceros.
2. Verifica el propósito y el acceso de cada copia.
3. Fija el borrado/la revocación y la evidencia de cumplimiento por ruta.

## Técnicas y ejemplos


## Evidencia

- Documento/configuración/diagrama fechado
- Referencia de revisión y responsable
- Decisión y limitaciones por obligación

## Resultado

- FAIL: Falta una obligación de datos, persistencia y retención, o contradice la evidencia.
- PASS: Cada dato tiene clasificación, lectores, destinos y ciclo de vida.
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


Límites: No extrapoles el resultado a versiones o rutas no probadas.

Revisión independiente: pending. La fieldcard no implica ejecución contra un sistema real.
