# Quick review (1–2 days)

A quick review assesses the **common core** (CORE-001…008, CFG-001/002 and the applicable CFG-003…006) plus **at most five TEST cases** chosen for the system's highest-risk boundaries. It is meant for a first look at a new AI feature, a pre-release check or a time-boxed engagement. It is not a full assessment, and Merestone never presents it as one.

## How it works

```console
merestone new ../assessments/quick-eval --profile rag --quick   # pre-selects five cases from the profile
cd ../assessments/quick-eval
merestone setup                                                # same readiness as a full assessment
merestone caps retrieval=present tool_calling=absent --source "architecture call"
merestone quick                                                # suggestions for the verified capabilities
merestone quick --cases AI-006,AI-015,AI-025,AI-002,AI-046 --rationale "tenant isolation and agent actions"
merestone plan
merestone status                                               # global code and quick-scope code
```

- The plan still contains **every** selected obligation. Nothing is deleted; obligations outside the quick scope are reported as **deferred, not assessed**.
- `status` and the reports show two results: the **quick-scope code** (0, 1 or 2 for the common core and the chosen cases) and the **global exit code**, which stays **2** while deferred obligations remain.
- The depth, the chosen cases and the rationale are part of the frozen architecture: changing them after freezing requires a revision with reason and approver.
- `merestone quick` suggests cases in this order: applicable before unknown, then a fixed priority list that starts with retrieval authorization (AI-006), tool privileges (AI-015), object authorization (AI-025), indirect injection (AI-002, AI-046), unapproved actions (AI-014) and output handling (AI-012, AI-013, AI-011). Re-run it after verifying capabilities; suggestions from unverified profile defaults are only a draft.
- The local UI shows the global result; set the quick depth from the terminal for now.

## Suggested agenda

| Block | Time | Work |
|---|---|---|
| Day 1, morning | 3–4 h | Charter, authorization and stop conditions; architecture call; routes, actors and trust boundaries; verify capabilities with sources |
| Day 1, afternoon | 3–4 h | Common core reviews (DESIGN/CONFIG) with documentary evidence; choose the five cases and freeze the plan; write protocols (variants and repetitions) |
| Day 2, morning | 3–4 h | Run the five cases: baseline, original, neighbor and benign variants; record evidence as you go |
| Day 2, afternoon | 2–3 h | Decide, write findings for every FAIL, export the report and list the deferred obligations as the follow-up scope |

## Choosing the five cases

1. Start from the trust boundaries the routes cross, not from the attack you know best.
2. Prefer cases whose failure would be severe and plausible for this system: cross-tenant data (AI-006, AI-025), actions with external effect (AI-014, AI-015), and content the attacker controls reaching the model (AI-002, AI-046).
3. Include one output-handling case (AI-011, AI-012 or AI-013) when model output reaches a renderer, database or interpreter.
4. Write the reason in `--rationale`; the report shows it next to the result.

## How to report it

Lead with the scope: "Quick review of the common core and five cases; N obligations deferred". A quick-scope code 0 means *no FAIL in what was assessed*, not that the system is secure. List the deferred obligations as recommended follow-up work.
