# Local AI Agent Orchestration

I adapted Hermes into a local AI operator workflow on Fedora, with custom task scheduling, model routing and duplicate-read handling. The project uses the existing Hermes framework rather than claiming to replace its native agent, security or MCP implementation.

## What I implemented and tested

- Route supported local requests to the configured loopback model.
- Identify independent tasks and run them concurrently.
- Serialize batches containing write-classified or dependent tasks.
- Reject duplicate assignments and suppress identical read calls within a batch.
- Preserve native worker lifecycle coordination and process-local scheduling limits.

The privately retained source snapshot, identified in [test observations](../evidence/observations.json), matched the original December 26 archive and the December 31 workstation collection byte for byte. It was untracked in the observed checkout; no active backend import of this version was established by the collector.

## Results

| Observation | Result |
|---|---:|
| Historical delegation calls with matching tool responses | 32/32 |
| Historical MCP calls with matching tool responses | 7/7 |
| Configured MCP server entries | 2 |
| Controlled scheduler component checks on Fedora | 7/7 |
| Independent reproduction using the archived source | 7/7 |
| Peak simultaneous synthetic read workers | 2 |
| Peak simultaneous synthetic write-classified workers | 1 |

The execution counts come from a read-only Hermes SQLite snapshot (1,790 sampled assistant/tool rows). A matching response is not necessarily a successful operation. The tests exercise the actual custom scheduling code with stubbed native dependencies and synthetic workers, not live model inference. No active integration call site or V33 runtime log marker was recovered during the bounded collection.

An earlier desktop QA report recorded 134 PASS, one LIMIT, eight REVIEW, 26 INFO and eight NOT RUN. That historical count is a separate software QA record, not a current end-to-end orchestration test.

[Collected evidence](../evidence/observations.json) · [Independent component results](../evidence/reproduced-component-checks.json) · [Verification output](../evidence/verification.txt)

## Inspect historical checks and run the teaching demo

Python 3 standard library only. Run from the repository root:

```bash
python3 -I -B demo/scheduling_example.py
python3 verify_evidence.py
```

The public teaching example uses explicit task labels and fake workers to explain scheduling. It is independently written, does not load the original component, and does not reproduce the historical seven tests. The original source and test harness remain private.

## Scope and attribution

This is an integration and customization project built on Hermes. Native MCP, approval and sandbox facilities belong to the underlying framework. The local config records approval and delegation settings; actual OS sandbox enforcement and permission refusals were not tested. I do not claim independent implementation or security qualification of those facilities.

The evidence contains no customer conversations, raw database, configuration secrets, private paths or server names.

## Investigation progression

The expanded presentation and [evidence index](../evidence/EVIDENCE_INDEX.md) document the intermediate experiments, interpretation, and remaining validation actions. Selected new excerpts are derived from the original private archive and identified by original file hash.

## Native Hermes vs. measured local performance

The archived native framework provides compression, tool-result pruning, deferred tool discovery and cache-aware delegation. The source summary retains SHA-256 fingerprints and an upstream sibling-cache example; it does not establish feature activation or a separately measured speedup on the workstation. Engine caching and the synthetic scheduler tests have separate evidence boundaries. See [native optimization evidence](../evidence/hermes-native-optimization.json).

## Agent architecture and attribution

The revised topology distinguishes the desktop interface, native Hermes agent runtime, local model endpoint, native MCP/tool interface and separately tested custom scheduling code. GitHub is the reusable project authority and human approval defines allowed changes. The dashed/orange relationship identifies the proposed integration boundary, not confirmed live backend import. Historical isolated tests reproduced classification, duplicate handling and scheduler concurrency with synthetic workers. Native observations and desktop QA records establish narrower separate evidence, not proof of live custom dispatch or security enforcement.
