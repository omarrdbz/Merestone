# Independent review package

Status: **PENDING — no reviewer has been engaged yet.** Finding and engaging an independent engineer is a human task for the project owner; this package prepares everything else so the review can start the day someone accepts.

Merestone has been checked only by its author and by automated suites. Its tests prove the contracts (plans, hashes, states), not that the method helps a practitioner find real weaknesses. An independent review is the step that can tell the difference.

## What the reviewer is asked to judge

| Question | Why it matters | Where to look |
|---|---|---|
| Q1. Can a practitioner who did not write Merestone run an assessment with it alone? | The playbook claims to be self-contained. | [start.md](../../playbook/start.md), a fieldcard, the CLI or UI |
| Q2. Are the fieldcards technically correct and sufficient to execute without asking the author? | Most fieldcards are generated from a template; some may be too generic to act on. | [catalog](../../playbook/catalog.md) |
| Q3. Does capability-based selection produce the right obligations for a real architecture, and nothing absurd? | Wrong selection silently drops or adds work. | `merestone plan`, the plan Markdown |
| Q4. Is the evidence model (baseline, reachability, identity, effect, cleanup) proportionate, or does it block legitimate decisions? | Too strict and nobody finishes; too loose and PASS means nothing. | [method](../../playbook/method/operations.md), `check-plan` |
| Q5. Are the external mappings (OWASP LLM 2026, ATLAS, Agentic, API, NIST, MCP) accurate? | Mappings were verified by the author only. | [references](../../playbook/method/references.md) |
| Q6. What important AI attack surface is missing? | Coverage gaps are invisible to the author. | [catalog](../../playbook/catalog.md), [techniques](../../playbook/techniques.md) |
| Q7. Is it worth the time compared with the reviewer's usual approach? | The decisive adoption question. | The reviewer's own experience |

Each question gets a verdict in the [findings form](review-findings-form.md): **holds / partly holds / does not hold / not assessed**, with evidence.

## Reviewer profile

- Has run at least one security assessment of an LLM application (RAG, agents, tool calling or MCP) for a client or an internal team.
- Did not contribute to Merestone and has no stake in its success.
- Comfortable with Python 3.10+, the command line and Docker (for the optional lab).
- Ideally from a different organization than the author.

Record any conflict of interest in the form. A reviewer who has seen the [lab](#optional-lab) answer key can do a *guided* review, not a blind one.

## Time budget

| Track | Effort | Covers |
|---|---|---|
| Light | ½ day | Q1, Q2 (5 fieldcards), Q5 (10 mappings), Q6, Q7 |
| Standard | 1–2 days | All questions on one real or lab system |
| Deep | 3–5 days | All questions, blind assessment of the lab following its protocol, and a second architecture |

## Steps

1. Build the frozen bundle (the author does this) and send it with this folder:
   ```console
   python scripts/build_review_bundle.py --out ../merestone-review-bundle.zip
   ```
   The bundle contains the repository at one commit, the outputs of the test suite, `validate-library` and `verify_delivery.py`, and a `BUNDLE.json` with the commit, date and SHA-256 of every file. The reviewer works from the bundle, so the version they judged is unambiguous.
2. The reviewer re-runs the checks (`python -m unittest discover -s tests`, `python fieldguide.py validate-library`, `python scripts/verify_delivery.py`) and compares with the bundled outputs.
3. The reviewer verifies the [claims register](claims-register.md) item by item.
4. The reviewer runs the [scripted exercise](reviewer-exercise.md) on a system they are authorized to test, or on the optional lab.
5. The reviewer fills in the [findings form](review-findings-form.md) and the existing [independent review template](../../templates/independent-review.md) for the assessment itself.
6. The author answers every finding in the form (accepted, rejected with reason, deferred) and links the resulting changes. Merestone never marks itself "independently reviewed": only the reviewer's signed form does.

## Optional lab

A deliberately vulnerable local lab (LedgerDesk, Damn Vulnerable LLM Agent and Damn Vulnerable MCP Server, with a blind protocol and a sealed answer key) exists outside this repository. If the reviewer will use it, a separate maintainer must calibrate and freeze the target universe before the reviewer starts, as its protocol requires. Ask the author for access.

## What this package does not do

- It does not find, contact or pay a reviewer. That remains with the project owner.
- It does not authenticate the reviewer's identity; the form records who they say they are and how to reach them.
- A positive review is an opinion about usefulness at one commit, not a certification of Merestone or of any assessed system.
