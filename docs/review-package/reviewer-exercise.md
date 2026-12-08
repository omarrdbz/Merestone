# Reviewer exercise

A scripted, time-boxed exercise that gives the review comparable evidence. Record the start and end time of every step in the [findings form](review-findings-form.md).

## Before you start

- You need written authorization for the system you will test, or use the optional lab.
- Create workspaces **outside** the framework folder.
- Do not ask the author questions during steps 1–4. Write every question you would have asked in the form instead; those questions are the most useful output.

## 1. Install and orient (target: 30 min)

```console
python -m pip install -e .
merestone doctor
merestone demo
```

Read [start.md](../../playbook/start.md) once. Note anything you had to read twice.

## 2. Inventory a real architecture (target: 1–2 h)

```console
merestone new ../review-ws --profile <closest profile> --guided
cd ../review-ws
merestone setup
merestone route edit ROUTE-1 --actor "..." --path "..."
merestone status
```

Describe at least two routes that cross different trust boundaries. Then freeze with `merestone plan` and record:
- number of obligations, applicable and unknown;
- obligations you think are **missing** for this system;
- obligations you think are **absurd** for this system.

## 3. Follow three fieldcards cold (target: 2–3 h)

Pick three TEST tasks from different modules, ideally including one generic-looking card. For each: `merestone show <TASK>`, then execute it as written. Record ambiguous steps, missing prerequisites, steps that only make sense to the author, and whether the oracle let you decide FAIL or PASS.

## 4. Record and decide (target: 1 h)

Record at least one trial per variant with real evidence (`merestone record`), decide the task (`merestone decide` or `merestone review`) and export the report (`merestone report --format html`). Note every time the tool refused something and whether the refusal was justified.

## 5. Compare with your usual approach (target: 30 min)

Write down what you would normally have done on this system in the same time, what Merestone made you do that you would have skipped (useful or not), and what it did not prompt you to do that you would have done.

## 6. Mappings and coverage (target: 1 h)

Check at least 10 mappings (claim C-10) and list attack surfaces you expected and did not find.
