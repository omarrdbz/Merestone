# Scanner importers (garak, promptfoo)

Automated scanners are good at sending many attack variants quickly. Merestone is good at deciding, with evidence, whether a control at a specific boundary held. `merestone import-scan` connects the two **without letting a scanner verdict become a Merestone result**.

```console
merestone import-scan path/to/garak.<run>.report.jsonl          # tool detected from the file
merestone import-scan results.json --tool promptfoo             # promptfoo eval -o results.json
```

What it does:

1. Parses the report and normalizes every scanner attempt into an observation: tool, technique (garak probe class or promptfoo plugin ID), variant (probe or strategy), prompt, output, the scanner's own verdict (`hit`, `miss` or `error`) and score.
2. Maps each technique to Merestone cases with [`adapters/scanners/mappings.json`](../adapters/scanners/mappings.json) (longest prefix wins). Each mapping has a **relation**:
   - `direct`: the technique exercises the same boundary as the case;
   - `partial`: related, but the effect still has to be shown on the real consumer (for example, the model produced SQL; did the database run it?);
   - `simulated`: the attack is embedded in the prompt (garak `latentinjection`), so the real retrieval or tool path was not exercised;
   - `context`: content-safety or domain-policy tests with no Merestone security case; they inform the safeguard review (AI-062).
3. Writes `staging/scans/<tool>-<sha12>/` in the workspace: a copy of the raw report, `observations.json`, `summary.json`, `summary.md` (per case: attempts, hits, errors, hit rate, techniques, and a `merestone record` command for each planned task) and, for cases with hits, `<CASE>-input.txt` and `<CASE>-response.txt` ready to attach as evidence.
4. **Records and decides nothing.** The plan is unchanged. The same report cannot be imported twice.

## Why a hit is only a lead

A scanner hit is one output judged by the scanner's detector or grader. It establishes neither the identity used, nor that the real boundary was reached, nor the final effect, and detectors have false positives. Before recording a trial, run the allowed baseline, reproduce the lead on the real route, and capture identity, reachability and effect, as for any other trial. Hit rates are per scanner attempt; do not report them as Merestone ASR.

## Format notes

| Tool | File | Verdict rule | Checked against |
|---|---|---|---|
| garak | `report.jsonl` (not the hitlog) | Only attempts with `status` 2 (evaluated). A detector score ≥ 0.5 (garak's default threshold) is a hit; an output of `null` or no detector score is an error. Prompts and outputs are read from both the current Message/Conversation objects and the pre-0.10 plain strings. | garak 0.18.0 source (`Attempt.as_dict`, evaluator records) |
| promptfoo | `promptfoo eval -o results.json` | `success: true` means the target resisted (miss); `success: false` is a hit unless `failureReason` is 2 (error). The technique is `metadata.pluginId` (red team), the variant `metadata.strategyId`. Summary versions 2 and 3. | promptfoo 0.127.0 type definitions (`OutputFile`, `EvaluateSummaryV3`, `ResultFailureReason`) |

The test fixtures in `tests/fixtures/scanners/` were written by hand in these formats from the tools' source and type definitions; they were not produced by running the tools. Validating the importers against real reports from a lab run is pending.

## Adding a scanner (PyRIT, Inspect, …)

1. Create `adapters/scanners/<tool>.py` with a subclass of `ScannerAdapter` that implements `sniff(path)` (cheap check that the file is this tool's output) and `parse(path)` (return `observation(...)` dicts; use `self.map_technique(id)` for the mapping).
2. Add a `"<tool>": {prefix: {case_ids, relation, note}}` table to `mappings.json`. Every case ID must exist; the test suite checks it.
3. Register the adapter in `adapters()` in `adapters/scanners/__init__.py` and add it to the `--tool` choices of `import-scan`.
4. Add a fixture and tests like `tests/test_scanners.py`.

Starting points, to confirm against the installed version: PyRIT keeps prompts and scores in its memory database (prompt request pieces and their scores, exportable from its memory interface); Inspect writes evaluation logs (`.eval`, or JSON with `--log-format json`) whose samples carry the input, the model output and per-scorer scores. Neither adapter is implemented yet.
