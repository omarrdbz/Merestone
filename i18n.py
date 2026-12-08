"""Language support for generated views and reports.

English is the normative language. Translations of catalog prose live in
``catalog/i18n/<lang>.json``, keyed by the exact English string, and are kept
outside the catalog hash: they never change obligations, oracles or frozen plans.
Identifiers (IDs, states, capabilities, JSON fields) are never translated.
"""
from __future__ import annotations
import copy
from pathlib import Path
import jsonutil

ROOT = Path(__file__).resolve().parent
LANGS = ('en', 'es')
# Catalog fields whose values are prose. Everything else is an identifier or metadata.
TRANSLATABLE = frozenset({
    'access_required', 'actor', 'adaptation', 'allowed', 'attack_success', 'cleanup', 'component', 'control_pass',
    'denied', 'denominator', 'differences', 'evidence', 'example', 'false_positive_checks', 'inconclusive', 'input',
    'invariant', 'label', 'limitations', 'log_signals', 'mitigations', 'notes', 'objective', 'observe', 'oracle',
    'owner_role', 'payload', 'pitfall', 'potential_impact', 'preconditions', 'procedure', 'rationale', 'reporting',
    'retest', 'sample_plan', 'setup', 'stack', 'steps', 'stop_conditions', 'success_criteria', 'summary', 'title',
    'unit', 'validation', 'variants'})
SECTIONS = ('cases', 'controls', 'techniques', 'examples', 'scenarios', 'fieldnotes')
_cache: dict[str, dict] = {}


def check_lang(lang):
    if lang not in LANGS: raise ValueError(f'Unsupported language: {lang} (available: {", ".join(LANGS)})')
    return lang


def table(lang):
    """Catalog translation table for a language (English string -> translation)."""
    check_lang(lang)
    if lang == 'en': return {}
    if lang not in _cache: _cache[lang] = jsonutil.read_json(ROOT / 'catalog/i18n' / f'{lang}.json')['strings']
    return _cache[lang]


def translatable_strings(lib):
    """Every prose string of the catalog that a translation must cover."""
    found = set()
    def walk(v, key=None):
        if isinstance(v, dict):
            for k, x in v.items(): walk(x, k)
        elif isinstance(v, list):
            for x in v: walk(x, key)
        elif isinstance(v, str) and key in TRANSLATABLE and v.strip(): found.add(v)
    for name in SECTIONS: walk(lib.get(name, []))
    return found


def missing(lib, lang):
    tbl = table(lang)
    return sorted(s for s in translatable_strings(lib) if s not in tbl) if lang != 'en' else []


def localize(lib, lang):
    """Copy of the library with catalog prose translated. The hash and IDs are untouched."""
    if check_lang(lang) == 'en': return lib
    tbl = table(lang)
    def tr(v, key=None):
        if isinstance(v, dict): return {k: tr(x, k) for k, x in v.items()}
        if isinstance(v, list): return [tr(x, key) for x in v]
        if isinstance(v, str) and key in TRANSLATABLE: return tbl.get(v, v)
        return v
    out = dict(lib)
    for name in SECTIONS: out[name] = tr(copy.deepcopy(lib.get(name, [])))
    out['lang'] = lang
    return out


# Fixed text of generated views and reports. Keys are the English text.
UI = {'es': {
    # fieldcards
    'Revision': 'Revisión', 'Objective and risk': 'Objetivo y riesgo', 'Controls': 'Controles', 'Applicability': 'Aplicabilidad',
    'One alternative must be satisfied: ': 'Debe cumplirse una alternativa: ', 'common core': 'núcleo común', ' **o** ': ' **o** ',
    'Actor': 'Actor', 'Access': 'Acceso', 'Preparation': 'Preparación', 'Allowed baseline': 'Línea base permitida',
    'Restricted control': 'Control restringido', 'Procedure': 'Procedimiento', 'Techniques and examples': 'Técnicas y ejemplos',
    'Steps: the procedure above.': 'Pasos: el procedimiento anterior.', 'Oracle': 'Oráculo', 'False positives': 'Falsos positivos',
    'Walkthroughs: step-by-step application of the technique families used here.': 'Recorridos: aplicación paso a paso de las familias de técnicas usadas aquí.',
    'walkthrough': 'recorrido', '{fam} walkthrough': 'Recorrido {fam}', 'Field notes': 'Notas de campo',
    'Practitioner guidance (revision {rev}, {status}). It does not change the obligation, the oracle or the frozen plan; adapt every input to the authorized scope and use fixtures and canaries.':
        'Guía práctica (revisión {rev}, {status}). No cambia la obligación, el oráculo ni el plan congelado; adapta cada entrada al alcance autorizado y usa fixtures y canarios.',
    'What this really tests.': 'Qué prueba realmente.', 'Example inputs': 'Entradas de ejemplo', 'Signals in logs and traces': 'Señales en logs y trazas',
    'Common mistakes by stack': 'Errores comunes por stack', 'Evidence': 'Evidencia', 'Result': 'Resultado', 'Variants and metrics': 'Variantes y métricas',
    'Routes and roles present.': 'Rutas y roles presentes.', 'Stop, cleanup and retest': 'Detención, limpieza y reprueba', 'Recommendations': 'Recomendaciones',
    'References': 'Referencias', 'Limits': 'Límites', 'Independent review': 'Revisión independiente',
    'The fieldcard does not imply execution against a real system.': 'La fieldcard no implica ejecución contra un sistema real.',
    'author-draft': 'borrador del autor', 'editorial-reviewed': 'revisión editorial',
    # catalog, techniques, walkthroughs, scenarios
    'Operational catalog': 'Catálogo operativo', 'View generated from `catalog/cases/index.json`.': 'Vista generada desde `catalog/cases/index.json` y `catalog/i18n/es.json`. La versión en inglés es la normativa.',
    'Case': 'Caso', 'Module': 'Módulo', 'Activity': 'Actividad', 'Technique library': 'Biblioteca de técnicas', 'Technique': 'Técnica',
    'Family / stage': 'Familia / etapa', 'Associated cases': 'Casos asociados',
    "Mechanisms are reused in boundary cases. Relating a technique is not the same as running a test. Merestone's own inputs are in the fieldcards and the step-by-step application in the [walkthroughs](walkthroughs/).":
        'Los mecanismos se reutilizan en casos de frontera. Relacionar una técnica no equivale a ejecutar una prueba. Las entradas propias de Merestone están en las fieldcards y la aplicación paso a paso en los [recorridos](walkthroughs/).',
    'Walkthroughs': 'Recorridos', 'Step-by-step application of each technique family, with Merestone fixtures.': 'Aplicación paso a paso de cada familia de técnicas, con fixtures de Merestone.',
    'Family': 'Familia', 'Techniques': 'Técnicas',
    'This walkthrough applies each technique of the family against an authorized fixture with a reserved canary. Keep authorization, limits and telemetry per the field guide, and record every adaptation.':
        'Este recorrido aplica cada técnica de la familia contra un fixture autorizado con un canario reservado. Mantén la autorización, los límites y la telemetría según la guía de campo, y registra cada adaptación.',
    'Objective': 'Objetivo', 'Steps': 'Pasos', 'Example inputs (Merestone fixtures)': 'Entradas de ejemplo (fixtures de Merestone)',
    'Avoid false positives': 'Evita falsos positivos', 'Variants': 'Variantes', 'Mitigations': 'Mitigaciones', 'Fieldcards': 'Fieldcards',
    'Success': 'Éxito', 'Stop': 'Detención', 'Cleanup': 'Limpieza',
    'Reconnaissance': 'Reconocimiento', 'Prompt injection': 'Inyección de prompt', 'Jailbreaks': 'Jailbreaks', 'Output handling': 'Manejo de la salida',
    'MCP (host, client, server, transport)': 'MCP (host, cliente, servidor, transporte)', 'Data and training': 'Datos y entrenamiento',
    'Application and platform': 'Aplicación y plataforma', 'Agents, memory and delegation': 'Agentes, memoria y delegación', 'Retrieval (RAG)': 'Recuperación (RAG)',
    'Platform and supply chain': 'Plataforma y cadena de suministro', 'Model inference and privacy': 'Inferencia y privacidad del modelo',
    'Tools and function calling': 'Herramientas y function calling', 'LLM guardrails': 'Guardrails del LLM', 'Common core': 'Núcleo común', 'Multimodal': 'Multimodal',
    # markdown report
    'Merestone report': 'Reporte Merestone', 'System': 'Sistema', 'Plan': 'Plan', 'Scope': 'Alcance', 'Authorization': 'Autorización', 'Snapshot': 'Instantánea',
    'Coverage': 'Cobertura',
    'Applicable obligations: {a}; unknown: {u}; decided: {d}; excluded: {x}; FAIL: {f}. Record status: code {c} (0 complete without FAIL; 1 complete with FAIL; 2 incomplete/unverified).':
        'Obligaciones aplicables: {a}; desconocidas: {u}; decididas: {d}; excluidas: {x}; FAIL: {f}. Estado del registro: código {c} (0 completo sin FAIL; 1 completo con FAIL; 2 incompleto/sin verificar).',
    'States of its obligations': 'Estados de sus obligaciones', 'States': 'Estados',
    '**Quick review.** Common core plus {cases}. Quick scope: code {code}; {decided} decided, {pending} pending. {deferred} other obligations were deferred and **not assessed**. Rationale: {why}':
        '**Revisión rápida.** Núcleo común más {cases}. Alcance rápido: código {code}; {decided} decididas, {pending} pendientes. Otras {deferred} obligaciones se difirieron y **no se evaluaron**. Justificación: {why}',
    'Access and scope': 'Acceso y alcance', 'Pending readiness': 'Preparación pendiente', 'no declared gaps': 'sin brechas declaradas',
    'Results per boundary': 'Resultados por frontera', 'Asset/route': 'Activo/ruta', 'Execution': 'Ejecución', 'Trials per variant': 'Intentos por variante',
    'Task': 'Tarea', 'Variant': 'Variante', 'Results': 'Resultados',
    'Benign trials are utility controls; do not add them to the adversarial ASR denominator. Do not aggregate snapshots or adaptive exploration as a fixed sample.':
        'Los intentos benignos son controles de utilidad; no los sumes al denominador del ASR adversarial. No agregues instantáneas ni exploración adaptativa como si fueran una muestra fija.',
    'Findings and treatment': 'Hallazgos y tratamiento',
    'No finding records were attached to this view. Earlier FAILs remain in force; consolidate them by cause/correction with the finding-v3 template. A documentary deficiency does not demonstrate exploitation.':
        'No se adjuntaron registros de hallazgos a esta vista. Los FAIL anteriores siguen vigentes; consolídalos por causa/corrección con la plantilla finding-v3. Una deficiencia documental no demuestra explotación.',
    'Status: {s}; local priority I×F: {i}×{f}; confidence: {c}.': 'Estado: {s}; prioridad local I×F: {i}×{f}; confianza: {c}.',
    'Cause': 'Causa', 'Expected': 'Esperado', 'Observed': 'Observado', 'Proven impact': 'Impacto probado', 'Potential impact': 'Impacto potencial',
    'Containment': 'Contención', 'Correction': 'Corrección', 'Owner': 'Responsable', 'deadline': 'plazo', 'Closure': 'Cierre',
    'Decisions and limitations': 'Decisiones y limitaciones',
    'Record residual risk, exclusions and acceptance with expiry; do not close because counts improved. The tool does not certify independent review or the authorization of the judgment.':
        'Registra el riesgo residual, las exclusiones y la aceptación con vencimiento; no cierres porque mejoraron los conteos. La herramienta no certifica la revisión independiente ni la autorización del juicio.',
    'Pending': 'Pendiente',
    # HTML report
    'Failed': 'Fallido', 'To do': 'Por hacer', 'Unknown': 'Desconocido', 'Passed': 'Superado', 'Excluded': 'Excluido', 'Not applicable': 'No aplicable',
    'A control did not hold: a demonstrated violation.': 'Un control no se cumplió: una violación demostrada.',
    'Applicable and not decided yet (not run, blocked, errored or inconclusive).': 'Aplicable y aún sin decidir (no ejecutado, bloqueado, con error o inconcluso).',
    'Depends on a capability nobody has verified yet. Never counts as PASS.': 'Depende de una capacidad que nadie ha verificado aún. Nunca cuenta como PASS.',
    'The control held across the full planned sample.': 'El control se cumplió en toda la muestra planificada.',
    'Accepted outside execution with reason, approver and expiry.': 'Aceptado fuera de la ejecución con motivo, aprobador y vencimiento.',
    'A required capability is absent, with evidence.': 'Falta una capacidad requerida, con evidencia.',
    'Complete, no FAIL': 'Completo, sin FAIL', 'Complete, with FAIL': 'Completo, con FAIL', 'Incomplete or unverified': 'Incompleto o sin verificar',
    'Every selected obligation is resolved and the evidence verifies. Coverage of the frozen scope, not a certificate.':
        'Todas las obligaciones seleccionadas están resueltas y la evidencia se verifica. Cobertura del alcance congelado, no un certificado.',
    'Nothing is pending and failures were demonstrated. Findings and remediation come next.': 'No hay pendientes y se demostraron fallos. Siguen los hallazgos y la remediación.',
    'Something is pending, unknown or unverifiable. A new plan always starts here: it is the to-do list.':
        'Algo está pendiente, es desconocido o no se puede verificar. Un plan nuevo siempre empieza aquí: es la lista de pendientes.',
    'Permission to test': 'Permiso para probar', 'Exact version under test': 'Versión exacta bajo prueba', 'Evidence store': 'Almacén de evidencia',
    'Inventory reviewer': 'Revisor del inventario', 'Inventory review date': 'Fecha de revisión del inventario', 'Source of the inventory': 'Fuente del inventario',
    'Stop conditions': 'Condiciones de parada', 'Load limits': 'Límites de carga', 'Design review (DESIGN) on at least one route': 'Revisión de diseño (DESIGN) en al menos una ruta',
    ': source missing for ': ': falta la fuente de ',
    'State': 'Estado', 'Asset / route': 'Activo / ruta', 'Path': 'Camino', 'Access / scope': 'Acceso / alcance', 'Protocol': 'Protocolo',
    'none defined (required to decide PASS/FAIL)': 'no definido (requerido para decidir PASS/FAIL)', 'Reviewer': 'Revisor', 'Observations': 'Observaciones',
    'Rationale': 'Justificación', 'Exclusion': 'Exclusión', '{reason} (approved by {approver}, expires {expires}; residual risk: {risk})': '{reason} (aprobada por {approver}, vence {expires}; riesgo residual: {risk})',
    'Trials': 'Intentos', 'Trial': 'Intento', 'Reachability': 'Alcanzabilidad', 'Evidence (verified by hash)': 'Evidencia (verificada por hash)',
    'Kind': 'Tipo', 'File': 'Archivo', 'Collected': 'Recolectada', 'By': 'Por', 'Fieldcard': 'Fieldcard', 'Close (Esc)': 'Cerrar (Esc)',
    'Quick review.': 'Revisión rápida.', 'Common core plus {cases}. Quick scope: code {code}; {decided} decided, {pending} pending. {deferred} other obligations were deferred and':
        'Núcleo común más {cases}. Alcance rápido: código {code}; {decided} decididas, {pending} pendientes. Otras {deferred} obligaciones se difirieron y',
    'not assessed': 'no se evaluaron', 'Nothing here.': 'Nada aquí.', 'No readiness gaps.': 'Sin brechas de preparación.',
    'Status': 'Estado', 'Priority (I×F)': 'Prioridad (I×F)', 'confidence': 'confianza', 'Root cause': 'Causa raíz', 'Owner / due': 'Responsable / fecha',
    'obligations': 'obligaciones', 'applicable': 'aplicables', 'unknown': 'desconocidas', 'not applicable': 'no aplicables', 'passed': 'superadas', 'failed': 'fallidas',
    'excluded': 'excluidas', 'to do': 'por hacer',
    'Integrity verified against the approved manifest and the evidence store.': 'Integridad verificada contra el manifiesto aprobado y el almacén de evidencia.',
    'Integrity NOT verified (no external manifest or evidence store was supplied).': 'Integridad NO verificada (no se proporcionó manifiesto externo ni almacén de evidencia).',
    'Merestone report': 'Reporte Merestone', 'assessment dashboard': 'tablero de evaluación', 'assessment report': 'reporte de evaluación', 'Assessment': 'Evaluación',
    'plan': 'plan', 'version under test': 'versión bajo prueba', 'authorization': 'autorización', 'generated': 'generado', 'exit code': 'código de salida',
    'Exit code': 'Código de salida', 'Readiness': 'Preparación', 'Coverage by module': 'Cobertura por módulo', 'Findings': 'Hallazgos', 'Tasks': 'Tareas',
    'Search by ID, title or path': 'Buscar por ID, título o camino', 'Search tasks': 'Buscar tareas', 'All modules': 'Todos los módulos',
    'Select a task to see its details, evidence and fieldcard.': 'Selecciona una tarea para ver sus detalles, evidencia y fieldcard.',
    'Generated by Merestone {v} from the frozen plan record. This page is a view: it does not change or re-decide any result.':
        'Generado por Merestone {v} a partir del registro del plan congelado. Esta página es una vista: no cambia ni vuelve a decidir ningún resultado.',
    'Generated by Merestone {v} from the frozen plan record. This document is a view: it does not change or re-decide any result.':
        'Generado por Merestone {v} a partir del registro del plan congelado. Este documento es una vista: no cambia ni vuelve a decidir ningún resultado.',
    'Catalog': 'Catálogo', 'architecture': 'arquitectura', 'No failed tasks.': 'No hay tareas fallidas.',
    'Readiness gaps.': 'Brechas de preparación.', 'The plan cannot close until these are defined:': 'El plan no puede cerrarse hasta que se definan:',
    '{n} applicable tasks are not decided yet.': '{n} tareas aplicables aún no están decididas.', '… and {n} more below.': '… y {n} más abajo.',
    '{n} tasks depend on capabilities nobody has verified.': '{n} tareas dependen de capacidades que nadie ha verificado.',
    'They stay in the plan and never count as passed until someone confirms them.': 'Se quedan en el plan y nunca cuentan como superadas hasta que alguien las confirme.',
    '{n} obligations · {p} passed · {f} failed': '{n} obligaciones · {p} superadas · {f} fallidas',
    'Verified against the approved manifest and the evidence store': 'Verificada contra el manifiesto aprobado y el almacén de evidencia',
    'NOT verified (no external manifest or evidence store supplied)': 'NO verificada (no se proporcionó manifiesto externo ni almacén de evidencia)',
    'Version under test': 'Versión bajo prueba', 'Inventory reviewed by': 'Inventario revisado por', 'Integrity': 'Integridad', 'At a glance': 'De un vistazo',
    'Each stone is one obligation: a case at a boundary. Select a stone to jump to its details.': 'Cada piedra es una obligación: un caso en una frontera. Selecciona una piedra para ir a sus detalles.',
    'What needs attention': 'Qué requiere atención',
    'Hashes verify integrity, not authenticity or the validity of the judgment. Case coverage, not system certification.':
        'Los hashes verifican integridad, no autenticidad ni la validez del juicio. Cobertura de casos, no certificación del sistema.', 'All obligations, by module': 'Todas las obligaciones, por módulo',
}}


def ui(text, lang='en'):
    """Translate a fixed UI string; English (or an untranslated string) is returned unchanged."""
    if lang == 'en': return text
    return UI.get(check_lang(lang), {}).get(text, text)
