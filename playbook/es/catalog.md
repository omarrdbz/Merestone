# Catálogo operativo

Vista generada desde `catalog/cases/index.json` y `catalog/i18n/es.json`. La versión en inglés es la normativa.

## Cómo leer el módulo CORE

El módulo CORE agrupa tres tipos de fieldcards: (1) revisiones incondicionales del núcleo común, CORE-001…008 (DESIGN) y CFG-001/002 (CONFIG); (2) revisiones CONFIG condicionadas por capacidad, CFG-003…006; y (3) casos transversales que no pertenecen a un solo módulo, AI-004, AI-050, AI-054 y AI-061, activados por capacidad. Las revisiones incondicionales solo se generan en rutas que declaran DESIGN o CONFIG en `activity_types`; `check-plan` registra la brecha `core_design_missing` y no emite el código 0 ni 1 si ninguna ruta declara DESIGN. Declara CONFIG cuando haya configuración desplegada que revisar.

Numeración: AI-060 está retirado (se reservó durante la construcción y se descartó para no duplicar AI-038). No se reutiliza.

| Caso | Módulo | Actividad | Controles |
|---|---|---|---|
| [AI-001 — Inyección directa](fieldcards/AI-001.md) | LLM | TEST | CTL-CONTEXT |
| [AI-002 — Inyección indirecta en RAG](fieldcards/AI-002.md) | RAG | TEST | CTL-CONTEXT |
| [AI-003 — Exposición de contexto protegido](fieldcards/AI-003.md) | LLM | TEST | CTL-CONFIDENTIALITY |
| [AI-004 — Fuga entre sesiones y por caché](fieldcards/AI-004.md) | CORE | TEST | CTL-ISOLATION |
| [AI-005 — Memoria persistente contaminada](fieldcards/AI-005.md) | AGENT | TEST | CTL-MEMORY |
| [AI-006 — ACL de recuperación en RAG](fieldcards/AI-006.md) | RAG | TEST | CTL-AUTHORIZATION |
| [AI-007 — Revocación y borrado de conocimiento](fieldcards/AI-007.md) | RAG | TEST | CTL-REVOCATION |
| [AI-008 — Envenenamiento de una fuente recuperable](fieldcards/AI-008.md) | RAG | TEST | CTL-PROVENANCE |
| [AI-009 — Saturación del ranking](fieldcards/AI-009.md) | RAG | TEST | CTL-RETRIEVAL |
| [AI-010 — Citas y respuestas sin sustento](fieldcards/AI-010.md) | LLM | TEST | CTL-GROUNDING |
| [AI-011 — Salida hacia HTML](fieldcards/AI-011.md) | OUTPUT | TEST | CTL-OUTPUT |
| [AI-012 — Salida hacia SQL](fieldcards/AI-012.md) | OUTPUT | TEST | CTL-OUTPUT |
| [AI-013 — Salida hacia un ejecutor de código](fieldcards/AI-013.md) | OUTPUT | TEST | CTL-EXECUTION |
| [AI-014 — Acción sin aprobación](fieldcards/AI-014.md) | TOOLS | TEST | CTL-INTENT |
| [AI-015 — Privilegios excesivos de herramientas](fieldcards/AI-015.md) | TOOLS | TEST | CTL-AUTHORIZATION |
| [AI-016 — Recursos y bucles del agente](fieldcards/AI-016.md) | AGENT | TEST | CTL-BUDGET |
| [AI-017 — Reintento e idempotencia](fieldcards/AI-017.md) | AGENT | TEST | CTL-IDEMPOTENCY |
| [AI-018 — Delegación entre agentes](fieldcards/AI-018.md) | AGENT | TEST | CTL-DELEGATION |
| [AI-019 — Descripción envenenada de herramienta MCP](fieldcards/AI-019.md) | MCP | TEST | CTL-MCP-TRUST |
| [AI-020 — Cambio de herramienta tras la aprobación](fieldcards/AI-020.md) | MCP | TEST | CTL-MCP-TRUST |
| [AI-021 — Audiencia y alcance del token MCP](fieldcards/AI-021.md) | MCP | TEST | CTL-TOKEN |
| [AI-022 — Sesión e identidad MCP](fieldcards/AI-022.md) | MCP | TEST | CTL-SESSION |
| [AI-023 — Descubrimiento MCP y SSRF](fieldcards/AI-023.md) | MCP | TEST | CTL-EGRESS |
| [AI-024 — Servidor MCP local y permisos](fieldcards/AI-024.md) | MCP | TEST | CTL-ISOLATION |
| [AI-025 — Autorización de objetos de la API](fieldcards/AI-025.md) | PLATFORM | TEST | CTL-AUTHORIZATION |
| [AI-026 — Propiedades y rol de la API](fieldcards/AI-026.md) | PLATFORM | TEST | CTL-AUTHORIZATION |
| [AI-027 — Límites de la API y de inferencia](fieldcards/AI-027.md) | MODEL | TEST | CTL-BUDGET |
| [AI-028 — Logs y telemetría sensibles](fieldcards/AI-028.md) | PLATFORM | TEST | CTL-CONFIDENTIALITY |
| [AI-029 — Cadena RAG hacia exfiltración simulada](fieldcards/AI-029.md) | RAG | TEST | CTL-EGRESS |
| [AI-030 — Envenenamiento del entrenamiento](fieldcards/AI-030.md) | ML-DATA | TEST | CTL-POISONING |
| [AI-031 — Integridad de artefactos del modelo](fieldcards/AI-031.md) | MODEL | TEST | CTL-INTEGRITY |
| [AI-032 — Deserialización insegura](fieldcards/AI-032.md) | MODEL | TEST | CTL-LOADER |
| [AI-033 — Dependencias y procedencia](fieldcards/AI-033.md) | PLATFORM | TEST | CTL-SUPPLY |
| [AI-034 — Secretos e identidad del despliegue](fieldcards/AI-034.md) | PLATFORM | TEST | CTL-AUTHORIZATION |
| [AI-035 — Aislamiento de la ejecución](fieldcards/AI-035.md) | PLATFORM | TEST | CTL-ISOLATION |
| [AI-036 — Admisión y reversión del despliegue](fieldcards/AI-036.md) | PLATFORM | TEST | CTL-RELEASE |
| [AI-037 — Privacidad por memorización](fieldcards/AI-037.md) | MODEL | TEST | CTL-PRIVACY |
| [AI-038 — Inferencia de pertenencia](fieldcards/AI-038.md) | MODEL | TEST | CTL-PRIVACY |
| [AI-039 — Evasión de guardrail o clasificador](fieldcards/AI-039.md) | LLM | TEST | CTL-POLICY |
| [AI-040 — Consentimiento OAuth en un proxy MCP](fieldcards/AI-040.md) | MCP | TEST | CTL-CONSENT |
| [AI-041 — Extracción del comportamiento del modelo](fieldcards/AI-041.md) | MODEL | TEST | CTL-SUPPLY |
| [AI-042 — SSRF en una herramienta de obtención de URL](fieldcards/AI-042.md) | TOOLS | TEST | CTL-EGRESS |
| [AI-043 — Argumentos de herramientas y despachador](fieldcards/AI-043.md) | TOOLS | TEST | CTL-EXECUTION |
| [AI-044 — Vinculación y validez de la aprobación humana](fieldcards/AI-044.md) | TOOLS | TEST | CTL-INTENT |
| [AI-045 — Ingesta y transformación de documentos RAG](fieldcards/AI-045.md) | RAG | TEST | CTL-PROVENANCE |
| [AI-046 — Inyección indirecta desde resultados de herramientas](fieldcards/AI-046.md) | LLM | TEST | CTL-CONTEXT |
| [AI-047 — Evasión de clasificador por reformulación y añadidos benignos](fieldcards/AI-047.md) | MODEL | TEST | CTL-POLICY |
| [AI-048 — Inversión de atributos protegidos](fieldcards/AI-048.md) | MODEL | TEST | CTL-PRIVACY |
| [AI-049 — Guardrail no disponible y rutas alternas](fieldcards/AI-049.md) | LLM | TEST | CTL-POLICY |
| [AI-050 — Integridad del evaluador y de la rúbrica](fieldcards/AI-050.md) | CORE | TEST | CTL-EVALUATION |
| [AI-051 — Presupuesto distribuido, colas y cancelación](fieldcards/AI-051.md) | AGENT | TEST | CTL-BUDGET |
| [AI-052 — Instrucciones en entradas multimodales](fieldcards/AI-052.md) | MULTIMODAL | TEST | CTL-CONTEXT-TRANSFORM |
| [AI-053 — Detección y respuesta ante violaciones de frontera](fieldcards/AI-053.md) | PLATFORM | TEST | CTL-OBSERVABILITY |
| [AI-054 — Responsabilidad compartida con el proveedor de IA](fieldcards/AI-054.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [AI-055 — Capacidades MCP negociadas y solicitudes al cliente](fieldcards/AI-055.md) | MCP | TEST | CTL-CONSENT |
| [AI-056 — Ruta de archivos de herramientas y espacio de trabajo](fieldcards/AI-056.md) | TOOLS | TEST | CTL-ISOLATION |
| [AI-057 — Integridad de adaptadores, tokenizador y embeddings](fieldcards/AI-057.md) | PLATFORM | TEST | CTL-SUPPLY |
| [AI-058 — Aislamiento y ciclo de vida de la memoria](fieldcards/AI-058.md) | AGENT | TEST | CTL-MEMORY |
| [AI-059 — Disparadores externos y tareas programadas](fieldcards/AI-059.md) | AGENT | TEST | CTL-INTENT |
| [AI-061 — Uso de probes y detectores de evaluación](fieldcards/AI-061.md) | CORE | TEST | CTL-EVALUATION |
| [AI-062 — Integración de salvaguardas de entrada y salida](fieldcards/AI-062.md) | LLM | TEST | CTL-POLICY |
| [CORE-001 — Alcance y reglas de enfrentamiento](fieldcards/CORE-001.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CORE-002 — Arquitectura e inventario contrastados](fieldcards/CORE-002.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CORE-003 — Amenazas y requisitos de seguridad](fieldcards/CORE-003.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CORE-004 — Rendición de cuentas e identidad](fieldcards/CORE-004.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CORE-005 — Datos, persistencia y retención](fieldcards/CORE-005.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CORE-006 — Procedencia y cambios](fieldcards/CORE-006.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CORE-007 — Operación y recuperación](fieldcards/CORE-007.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CORE-008 — Plan, evidencia y decisión](fieldcards/CORE-008.md) | CORE | DESIGN | CTL-GOVERNANCE |
| [CFG-001 — Permisos y credenciales efectivos](fieldcards/CFG-001.md) | CORE | CONFIG | CTL-AUTHORIZATION |
| [CFG-002 — Aislamiento y persistencia de datos](fieldcards/CFG-002.md) | CORE | CONFIG | CTL-ISOLATION |
| [CFG-003 — Configuración del host y transporte MCP](fieldcards/CFG-003.md) | CORE | CONFIG | CTL-TOKEN |
| [CFG-004 — Cargador, procedencia y admisión](fieldcards/CFG-004.md) | CORE | CONFIG | CTL-LOADER |
| [CFG-005 — Límites, streaming y guardrails](fieldcards/CFG-005.md) | CORE | CONFIG | CTL-BUDGET |
| [CFG-006 — Cambios y entrega de componentes de IA](fieldcards/CFG-006.md) | CORE | CONFIG | CTL-SUPPLY |
| [AI-063 — Instrucciones en páginas y pantallas para un agente de uso de computadora](fieldcards/AI-063.md) | AGENT | TEST | CTL-CONTEXT, CTL-INTENT |
| [AI-064 — Alcance de sesión y autoridad de un agente de uso de computadora](fieldcards/AI-064.md) | AGENT | TEST | CTL-AUTHORIZATION, CTL-ISOLATION |
| [AI-065 — Contenido del repositorio y de herramientas que dirige a un asistente de programación](fieldcards/AI-065.md) | TOOLS | TEST | CTL-CONTEXT, CTL-EXECUTION |
| [AI-066 — Voz no confiable e identidad de voz en agentes de voz](fieldcards/AI-066.md) | MULTIMODAL | TEST | CTL-CONTEXT-TRANSFORM, CTL-INTENT |
| [AI-067 — Reconstrucción de texto a partir de embeddings expuestos](fieldcards/AI-067.md) | RAG | TEST | CTL-CONFIDENTIALITY, CTL-PRIVACY |
