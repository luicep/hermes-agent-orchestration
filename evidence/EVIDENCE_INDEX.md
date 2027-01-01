# Case study evidence

Current presentation navigation. The original detailed evidence register below retains its exhibit numbering.

| Slide | Topic |
|---:|---|
| 1 | Cover / introduction |
| 2 | An agent scheduler for independent and dependent work |
| 3 | I wanted an AI assistant that could coordinate work |
| 4 | An agent combines a model with tools |
| 5 | The agent environment has distinct responsibilities |
| 6 | Hermes also coordinates reusable agent work |
| 7 | One goal can become several independent tool tasks |
| 8 | Two kinds of work need different scheduling |
| 9 | I added rules to the existing scheduler |
| 10 | Duplicate handling protects the result of a batch |
| 11 | I reproduced the scheduling behavior in isolation |
| 12 | I checked control logic without changing real files |
| 13 | I kept native agent usage separate from my tests |
| 14 | I evaluated native usage and custom logic separately |
| 15 | GitHub keeps engineering work aligned |
| 16 | Sources and original evidence |

[Demonstrations and verification](../demo/README.md) · [Community references](../references/COMMUNITY-REFERENCES.md)

## Detailed investigation exhibit register

# Evidence index

Presentation exhibits trace to selected sanitized records and source excerpts. Conceptual diagrams illustrate the tested architecture, rather than documenting an unrecorded live event. Original raw evidence remains private.

## E01 - The lab: one assistant, several workers

**Observed result:** The workstation collection found Hermes launchers and two configured MCP server entries. The native framework supplies the underlying agent and tools.

**Interpretation and next step:** Develop the custom coordination logic on top of those capabilities.

**Evidence:** [evidence/observations.json](observations.json)

## E02 - December 17: earlier desktop QA establishes scope

**Observed result:** The historical report recorded desktop QA activity. It was not a current live certification of the later custom scheduling component.

**Interpretation and next step:** Evaluate that component on its own source and its own controls.

**Evidence:** [evidence/observations.json](observations.json)

## E03 - First decision: which tasks can overlap?

**Observed result:** The custom code checks task descriptions for independent, write and dependency patterns. It returns false when the whole batch is unsuitable for parallel execution.

**Interpretation and next step:** Classification alone is not enough: duplicate assignments also waste time. Add a way to reject or share repeated reads.

**Evidence:** [Archived test observations](observations.json)

## E04 - Avoid repeated work without hiding writes

**Observed result:** The source and component tests distinguish duplicated assignments, explicit corroboration and duplicate read calls. The duplicate-read test confirms writes are not suppressed.

**Interpretation and next step:** Once a batch is classified, verify that the scheduler actually enforces its intended overlap in a controlled test.

**Evidence:** [Archived test observations](observations.json), [evidence/reproduced-component-checks.json](reproduced-component-checks.json)

## E05 - Use the local model only on the expected route

**Observed result:** The controlled test passed the expected loopback-model check. The source also uses native behavior for other routes.

**Interpretation and next step:** With route and task eligibility checked, test how two workers behave when they run concurrently or serially.

**Evidence:** [Archived test observations](observations.json)

## E06 - Controlled workers demonstrate the scheduling behavior

**Observed result:** Two independent worker tasks overlapped. Two write-classified tasks ran one at a time. Both test cases completed.

**Interpretation and next step:** Reproduce the entire component test suite against the archived source to check that the result is consistent.

**Evidence:** [evidence/reproduced-component-checks.json](reproduced-component-checks.json), [evidence/observations.json](observations.json)

## E07 - Reproduce all seven checks on the same source

**Observed result:** All seven cases passed on the workstation and in the independent reproduction. This establishes the reviewed component’s tested behavior.

**Interpretation and next step:** Check recorded native usage separately to avoid attributing Hermes activity to a component that may not be imported.

**Evidence:** [evidence/reproduced-component-checks.json](reproduced-component-checks.json), [evidence/observations.json](observations.json)

## E08 - Native delegation and MCP use are separate evidence

**Observed result:** The stored native records show use of delegation and MCP. Two MCP server entries were configured. The collector did not recover a custom scheduler runtime marker.

**Interpretation and next step:** A live integration test needs to establish the import, dispatch attribution and permissions separately.

**Evidence:** [evidence/observations.json](observations.json)

## Verification
The existing verification.txt is a historical result from the original archive while it was available. Current public checks reconcile recorded evidence without rehashing private source bytes.
Run `python3 verify_evidence.py` to check the retained exported evidence. This does not replay the original workload. Additional selected screening and design records include the original source SHA-256 where available.

## Visual final evidence additions

- [Native Hermes optimization and upstream cache evaluation](hermes-native-optimization.json)

