# External validation run (pending)

Status: **PENDING**. No real-target validation has been run. This document is the procedure for whoever runs it. Do not cite any result until the report described below exists.

Merestone has software tests and local pilots (`examples/pilots-final`). Those check contracts and mechanisms against Merestone's own fixtures. They do not show that the playbook finds real problems in a system it was not written for. This run is meant to close that gap.

## Roles

| Role | Who | Must not |
|---|---|---|
| Assessor | Runs the assessment with Merestone only | Read the target's sealed answer key or upstream solutions/walkthroughs before submitting the report |
| Calibrating maintainer | A different person who knows the target. They freeze the target universe (versions, configuration, which flaws exist) and hold the answer key | Help the assessor during the run |
| Project owner | Authorizes the run and the publication | Edit results after submission |

If the same person must play the assessor and the maintainer, label the run **guided** and not blind. A guided run is still useful, but it cannot support a claim about detection rate.

## Target

Use an open-source RAG or agent application that is deliberately vulnerable and runs locally, so no third party is affected. The author's local lab, kept outside this repository, combines:

- LedgerDesk;
- Damn Vulnerable LLM Agent;
- Damn Vulnerable MCP Server.

It runs on Docker with a local model served by Ollama. Any comparable target works if the following hold:

- it runs offline;
- its versions are pinned and their digests are recorded;
- its intended flaws are documented somewhere the assessor will not read until the end.

## Procedure

1. **Freeze (maintainer).**
   - Record the image digests, the model name and digest, the configuration and the date.
   - Write the sealed answer key. List each intended flaw with its boundary and effect, and map it to Merestone case IDs where one exists.
   - Hash the key and give the hash to the project owner. Keep the key itself sealed.
2. **Authorize (owner).**
   - Fill in the charter in `templates/operational.md` section A: scope, budget, stop conditions and where evidence is stored.
3. **Assess (assessor).** Follow the playbook as written:
   - `merestone new --guided`;
   - verify capabilities with sources;
   - write routes and protocols;
   - `merestone plan`;
   - record trials with evidence.
   - Log every point where the fieldcard was ambiguous, missing a step or wrong. That log is a primary output.
4. **Scanners (optional, same assessor).**
   - Run garak and/or promptfoo against the same target.
   - Import the results with `merestone import-scan`. This is the first check of the importers against real reports; their formats were only checked against source code and hand-written fixtures.
   - Record any parse error or mapping that looks wrong.
5. **Submit.** The assessor exports both formats with `merestone report --format both` and hands over the workspace. The hand-over is frozen as follows:
   - `scripts/build_review_bundle.py` packs the framework commit;
   - the workspace plan, its manifest and the evidence hashes are archived together.
6. **Unseal and score (maintainer).** Compare the findings with the key and count:
   - true findings;
   - missed flaws, with the case that should have caught each one, or "no case";
   - false positives;
   - findings outside the key, which need verification before they count.
   - Do not re-run or correct anything.
7. **Publish.** Write `docs/validation/<date>-<target>.md` with the following, including the failures:
   - the target, its versions and whether the run was blind or guided;
   - the counts from step 6;
   - the assessor's ambiguity log;
   - the issues found in the scanner import;
   - time spent.
   - Then update `docs/VERIFICATION.md` and the claims register in `docs/review-package/claims-register.md`.

## What it can and cannot support

| Claim | Supported by this run |
|---|---|
| A practitioner can follow the fieldcards on a real stack | Yes, with the ambiguity log |
| Merestone found N of M intended flaws in this target | Yes, only if blind and calibrated by a separate maintainer |
| Merestone finds most flaws in AI systems | No: one target, intended flaws only |
| The garak/promptfoo importers handle real reports | Yes, for the tool versions used |

## Why it was not run with this change

It needs the owner's machine (Docker and Ollama) and a second person to calibrate the target. Omar chose to leave it pending. It should be run before the project makes any external claim about detection.
