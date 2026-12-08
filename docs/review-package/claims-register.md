# Claims register

Every public claim that a reviewer should check, with how to check it. Mark each row **confirmed / partly / refuted / not checked** in the [findings form](review-findings-form.md).

| ID | Claim | Source | How to verify |
|---|---|---|---|
| C-01 | The library contains 80 cases, 31 controls, 90 techniques, 134 examples and 6 scenarios. | README | `python fieldguide.py validate-library` |
| C-02 | Every generated view (fieldcards, catalog, walkthroughs) matches the catalog and every local link resolves. | VERIFICATION | `python scripts/verify_delivery.py` returns no errors |
| C-03 | Only the Python standard library is required and nothing is sent to the network. | README | Read `pyproject.toml` (no dependencies); grep for `urllib.request`, `socket.connect`, `http.client`; run with networking disabled |
| C-04 | A PASS requires baseline, reachability, identity, effect, cleanup and the full planned sample. | start.md, IMPLEMENTATION | Try to `decide` a PASS with a missing trial or evidence kind; it must be refused |
| C-05 | Deleting tasks, hiding a FAIL or changing frozen fields is detected. | README | Edit a frozen plan by hand, run `check-plan`; tests `test_operational.py` |
| C-06 | Unknown capabilities are never treated as absent and cannot become PASS. | start.md | Set a capability to `unknown`, freeze, try to decide its tasks |
| C-07 | Capability selection does not assume that RAG includes tools, that an agent uses SQL, or that MCP has an LLM in scope. | start.md | Generate plans for the `rag`, `agent` and `mcp` profiles with tools/SQL/LLM absent and inspect the obligations |
| C-08 | The local UI binds to 127.0.0.1 only, checks Host and Origin, uses a session key and a strict CSP. | IMPLEMENTATION | Run `merestone ui`, try another Host header, a cross-origin POST and a request without the session cookie |
| C-09 | Evidence is hashed in the browser and re-hashed on arrival; a mismatch is refused. | IMPLEMENTATION | Upload with a tampered hash via the API |
| C-10 | External IDs were verified against the published sources on 2026-10-01 (OWASP LLM 2026, ATLAS 2026.09, OWASP Agentic 2026, OWASP API 2023, NIST AI RMF 1.0, NIST AI 100-2 E2025, MCP 2025-11-25). | references.md | Sample at least 10 mappings from `catalog/mappings/index.json` and check them against the URLs |
| C-11 | The example inputs and walkthroughs are original to Merestone and include no third-party course material. | README | Spot-check the walkthroughs and `catalog/examples/index.json` |
| C-12 | The three local pilots each produce a FAIL on the vulnerable configuration and a PASS on the corrected one. | VERIFICATION | `python adapters/local_pilots.py --out <new folder>` and read the summaries |
| C-13 | A fieldcard can be followed without instructions from the author. | start.md | Reviewer exercise, step 3 |
| C-14 | The method is adaptable to different architectures. | README tagline | Reviewer exercise on an architecture that is not one of the profiles |
| C-15 | Exit code 0 does not certify the system. | start.md | Read the report wording; confirm no artefact says "secure" or "certified" |

Claims C-13 and C-14 are the ones the automated suites cannot check at all.
