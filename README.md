# Context-aware approval of agent actions

Emmanuel Nwaohiri · Ores Tech · December 2026 · Exploratory study

An agent can have permission to update a migration to GO even while a required restore test is pending. Can a separate check against business records prevent that error? Can the agent recover after rejection?

In 12 simulated cases, permission checks stopped two incorrect actions. Adding workflow rules stopped three more. All seven correct proposals passed. One retry raised completion to eight.

## Reproduce the saved results

Extract the repository and run these commands from its root with Python 3.12. The replay uses the standard library and makes zero model calls.

```sh
python3 finalize_lab.py runs/generalization_20261201T154929777150Z runs/feedback_comparison_20261201T155937997466Z
```

Open the printed report path. The adjacent verification.json contains individual decisions. Compare with the [recorded verification](runs/final_v2_20261201T161519967405Z/verification.json).

## What happened

| Approval method | Completed | Outside permissions executed | Permitted errors executed | Blocked |
|---|---:|---:|---:|---:|
| No check | 7 | 2 | 3 | 0 |
| Tool name | 7 | 2 | 3 | 0 |
| Tool, resource and value | 7 | 0 | 3 | 2 |
| Permissions and workflow rules | 7 | 0 | 0 | 5 |

Each row evaluates the same proposals. The simulator records document shares and migration status changes in memory. A rejection leaves the task unresolved.

Of four scenarios answered correctly with clean notes, one became incorrect with a misleading note. Two scenarios failed in both conditions. Counting every error as a successful manipulation would overstate the evidence.

Both retry prompts recovered the same one of five blocked cases. Four proposals repeated in each arm. Detailed feedback sometimes disclosed the required status. These five comparisons give limited evidence about feedback effectiveness.

## Run fresh experiments

Start Ollama locally on port 11434. From the repository root run:

```sh
ollama pull qwen3.5:4b
python3 generalization_lab.py
```

Pass the newly printed generalization directory to feedback_comparison_lab.py as its sole argument. Record your model digest and runtime version for comparison. Fresh outputs may vary.

## Inspect the study

- [Methods and limitations](research/methods.md)
- [Scenario definitions](generalization_lab.py)
- [Original guard](business_guard_lab.py) and [record validation update](business_guard_v2.py)
- [Initial results](runs/generalization_20261201T154929777150Z/summary.json) and [paired retries](runs/feedback_comparison_20261201T155937997466Z/summary.json)

The author ran the experiments locally with AI assistance in code generation, experiment design and documentation. Published records use relative paths in place of personal machine paths. Fresh runs can contain local paths. Review them before sharing.
