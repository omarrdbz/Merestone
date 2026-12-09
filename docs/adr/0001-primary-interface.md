# ADR 0001: Which interface is primary

Status: **Accepted** (2026-12-08). Decision owner: project owner. Decision: **option 1, the guided CLI is the primary interface.**

## Context

Merestone has three ways in, all over the same engine (`operational.py`, `governance.py`, `jsonutil.py`):

| Interface | Size | Tests | What only it does |
|---|---|---|---|
| `fieldguide.py` → `operational.main` (engine CLI) | 4 lines + ~60 lines of argument parsing in `operational.py` | covered indirectly by `test_operational.py` (21) and `test_governance.py` (13) | `validate-library`, `render`, `init` with an explicit output path, `check-plan` on arbitrary files, catalog listings by family |
| `merestone.py` (guided CLI) | ~1,270 lines | `test_cli.py` (34) plus `test_quick.py`, `test_scanners.py` | workspaces, `setup`, routes, `quick`, `import-scan`, `record`/`decide`/`review` with automatic hashing, HTML report, `demo`, `doctor` |
| `merestone ui` (`ui_server.py` + `ui/app.html`) | ~560 + ~1,370 lines | `test_ui.py` (14) and `test_ui_client.cjs` (~32, needs Node) | visual route editor with trust-boundary marks, plan board, drag-and-drop evidence |

The UI already calls the guided CLI's command functions (`cmd_new`, `cmd_set`, `cmd_route`, `cmd_caps`, `cmd_protocol`, `cmd_plan`, `cmd_record`, `cmd_decide`, `cmd_review`, `cmd_report`) for every write, so it adds no rules of its own. The two newest features (quick review and scanner import) exist only in the guided CLI, which shows the drift risk: each feature now has to be designed three times or it silently becomes CLI-only.

Merestone is maintained by one person. The UI is the most expensive part to change (two languages, browser behavior, a second test runner) and the one most often edited in recent history (route editor, UX audit, save regressions).

## Options

1. **Guided CLI primary; UI as a companion; engine CLI for maintainers.** Every feature lands in `merestone.py` first, with tests. The UI exposes a feature only when it adds something a terminal cannot (visual routes, drag-and-drop evidence, the board) and otherwise links to the command. `fieldguide.py` stays for maintenance (`validate-library`, `render`) and automation.
2. **UI primary.** Optimizes for non-terminal users (the stated audience of the HTML report). Every feature needs browser work and client tests first; the CLI becomes a fallback.
3. **Keep all three at parity.** The status quo in intent; in practice it is already not true.

## Recommendation

**Option 1.** It matches where the rules and tests already are, keeps the UI honest (it cannot drift from rules it does not own) and makes the cost of a feature one implementation plus optional UI. Concretely:

- README and start.md present `merestone` as *the* way to run an assessment, `merestone ui` as the visual companion, and `fieldguide.py` under "maintenance and automation".
- A feature is "done" when it has CLI commands and tests. UI support is a separate, optional change.
- The UI shows a plain notice for CLI-only features in a workspace (for example "Quick review set from the terminal: common core + AI-006, …") instead of hiding them.
- `fieldguide.py` keeps its commands but is no longer documented as a user path; its `plan`/`check-plan`/`report` remain for scripting and for reproducing results independently of the guided CLI.

Consequences: users who never open a terminal get new features later; the project accepts that. If adoption data later shows most users are in the UI, revisit with option 2.

## Decision

The project owner accepted option 1 on 2026-12-08: the guided CLI (`merestone`) is the primary interface. `merestone ui` is the visual companion and `fieldguide.py` is the engine for maintenance and automation.

## Applying the decision

- README (English and Spanish): the engine section is presented as "maintenance and automation", after the guided CLI and the visual interface.
- `playbook/start.md` and `playbook/es/start.md`: the walkthrough keeps the engine commands, because they show each step of the method, but now opens by stating that `merestone` is the primary way to run an assessment and that these commands are for automation and independent reproduction.
- The UI shows a notice when a workspace uses a feature it does not edit: a quick-review depth set with `merestone quick`, and scanner leads imported with `merestone import-scan`. It names the terminal command instead of hiding the feature.
- New features follow the rule above: done when the CLI command and its tests exist; UI support is a separate, optional change.

The UI's Spanish mode (added after this decision) follows the same rule: it translates the interface, while messages printed by the CLI commands it calls stay in English until the CLI itself is translated.

## Related maintenance in the same change

- `scripts/update_manifest.py` regenerates `MANIFEST.sha256` from the tracked files (`--check` reports drift without writing). `main` had drifted for `ui/app.html` and `tests/test_ui_client.cjs`; a test now fails when the manifest is stale in a git checkout.
