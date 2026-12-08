# Fuentes y decisiones de mapeo

Consulta inicial: 27 de septiembre de 2026. OWASP/MCP/NIST consultados de nuevo el 28 de septiembre de 2026. Todos los IDs externos se reverificaron contra las fuentes publicadas el 1 de octubre de 2026 (ver [registro de verificación](#verificación-de-mapeos-externos-2026-10-01)). Los procedimientos de Merestone son originales. Los mapeos son asociaciones analíticas para trazabilidad, no equivalencias regulatorias, cobertura completa ni respaldo de las organizaciones citadas.

| ID | Fuente/versión | Uso |
|---|---|---|
| OWASP26 | [Repositorio oficial, lista final 2026](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/README.md) | Categoría de riesgo por caso; la página indica publicación el 4 de agosto de 2026 |
| OWASP25 | [Archivo OWASP LLM 2025](https://genai.owasp.org/llm-top-10/) | Edición anterior, conservada para comparar con la lista 2026 |
| NIST | [AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | Organización del proceso de gestión de riesgos |
| NIST-GAI | [NIST AI 600-1, 2024](https://doi.org/10.6028/NIST.AI.600-1) | Perfil complementario de IA generativa; no se atribuyen controles específicos sin un mapeo detallado |
| API | [OWASP API Security 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/) | Autorización de objetos/propiedades, consumo y SSRF |
| MCP | [Especificación MCP 2025-11-25: Security Best Practices](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices), [Sampling](https://modelcontextprotocol.io/specification/2025-11-25/client/sampling) y [Elicitation](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation) | Confused deputy, token passthrough, SSRF, secuestro de sesión, compromiso de servidor local y solicitudes del lado del cliente; las páginas pueden evolucionar |
| ATLAS | [Datos oficiales de MITRE ATLAS 2026.09](https://raw.githubusercontent.com/mitre-atlas/atlas-data/main/dist/v6/ATLAS-2026.09.yaml) | Casos con técnicas verificadas; versión de contenido 2026.09 y formato 6.0.0 |
| AGENTIC | [OWASP Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Relaciones parciales ASI02, ASI06, ASI07 y ASI09; no representan cobertura exhaustiva |

## Manejo de versiones

Se elige OWASP LLM **2026** para los mapeos nuevos. La página de archivo aún muestra 2025, así que cada referencia incluye el año. Correspondencias indicativas de categorías, sujetas a revisar su alcance: 2025 LLM01→2026 LLM01; LLM02→LLM02; LLM03→LLM04; LLM04→LLM05; LLM05→LLM10; LLM06→LLM03; LLM07→LLM08 (alcance ampliado); LLM08→LLM09; LLM09→LLM07; LLM10→LLM06. No trates esta tabla como igualdad de definiciones. Consulta las fuentes OWASP anteriores.

## Mapeo del proceso NIST AI RMF 1.0

| Función | Uso en Merestone | Evidencia de proceso |
|---|---|---|
| GOVERN | Responsables, autorizaciones, criterios y aceptación | Acta, políticas y decisiones |
| MAP | Contexto, arquitectura, activos y amenazas | Inventario y modelo de amenazas |
| MEASURE | Pruebas, métricas e incertidumbre | Ejecuciones, evidencia y evaluación |
| MANAGE | Remediación, reprueba y monitoreo | Tickets, cierres y regresión |

Mapeo propuesto por Merestone a nivel de función; no atestigua cumplimiento de subcategorías NIST. Los casos mantienen MEASURE como alineación de proceso, distinta de `related-risk` para OWASP.

## Fuentes locales

Las entradas de ejemplo y los [recorridos](../walkthroughs/) paso a paso son originales de Merestone y autocontenidos. Se escribieron para este marco.

Referencias adicionales: [NIST AML E2025](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) para terminología de ML y [ASVS](https://owasp.org/projects/asvs) para controles de aplicación. Se citan sin atribuir cumplimiento ni inventar controles específicos.

## Registro reproducible

Los [128 mapeos](../../../catalog/mappings/index.json) separan entidad, versión, ID, relación, justificación, alcance, URL, fecha y revisor editorial. La [instantánea de referencias](../../../catalog/sources/reference-snapshot.json) y [su hash](../../../catalog/sources/references.json) conservan los hechos normalizados usados para mapear. No son una copia completa de las páginas oficiales ni un commit upstream; ese commit no estaba disponible. Conserva el catálogo junto con cada evaluación.

## Mapeos añadidos después de 0.3.0

Los 14 mapeos de AI-063…AI-067 (agentes de uso de computadora, asistentes de programación, agentes de voz e inversión de embeddings) se añadieron el 2026-12-08 como borradores del autor. Usan los IDs OWASP LLM 2026 LLM01, LLM02, LLM03 y LLM09, recomprobados ese día contra el README oficial 2026, y la función MEASURE del NIST AI RMF. No han pasado por la verificación del 2026-10-01 de abajo.

## Verificación de mapeos externos (2026-10-01)

Cada ID externo usado en el catálogo se comprobó contra la fuente publicada. Resultado: todos los IDs existen y las relaciones son coherentes con las definiciones citadas. No hubo que eliminar ningún mapeo.

| Marco | Comprobado contra | Resultado |
|---|---|---|
| OWASP LLM 2026 | README oficial 2026 (publicado el 4 de agosto de 2026): LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM04 Supply Chain, LLM05 Data and Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling | 42 mapeos coherentes; la tabla de correspondencia 2025→2026 de arriba es correcta |
| MITRE ATLAS 2026.09 | Datos ATLAS 2026.09: AML.T0051 (.000 directa, .001 indirecta), AML.T0020 Training Data Poisoning, AML.T0010 AI Supply Chain Compromise (.001 AI Software, .003 Model), AML.T0024.000 Infer Training Data Membership | 10 mapeos coherentes |
| OWASP Agentic 2026 | Lista publicada (9 de diciembre de 2025): ASI02 Tool Misuse and Exploitation, ASI06 Memory and Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI09 Human-Agent Trust Exploitation | Coherente; el enlace de descarga con marca de tiempo se reemplazó por la página estable del recurso; se añadió AI-005 → ASI06 |
| OWASP API 2023 | API1 BOLA, API3 BOPLA, API4 Unrestricted Resource Consumption, API7 SSRF | Coherente |
| NIST AI RMF 1.0 / AI 100-2 E2025 | Playbook (GOVERN, MAP, MEASURE, MANAGE); AI 100-2 E2025 (24 de marzo de 2025) cubre ataques de evasión y privacidad | Coherente; solo alineación a nivel de función |
| MCP 2025-11-25 | Páginas Security Best Practices, Sampling y Elicitation | La relación genérica AI-055 → security_best_practices era imprecisa (esa página no cubre sampling ni elicitation) y ahora apunta a las consideraciones de seguridad de Sampling y Elicitation. Se añadieron secciones específicas para AI-021 (token passthrough), AI-022 (secuestro de sesión), AI-023 (SSRF), AI-024 (compromiso de servidor local) y AI-040 (confused deputy) |

Límites: los nombres de subtécnicas ATLAS se confirmaron con los datos ATLAS y listados secundarios porque el YAML completo es demasiado grande para revisarlo de una pasada; recompruébalo cuando ATLAS publique una versión nueva. Los mapeos siguen siendo relaciones analíticas, no equivalencia ni certificación.
