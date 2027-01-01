# Recorded results and limits

| Evidence | Result | Scope |
|---|---:|---|
| Component checks | 7/7 passed | Archive replay / synthetic worker checks |
| Independent-worker concurrency | Peak 2 | Simulated workers |
| Write-classified concurrency | Peak 1 | Simulated workers |
| Native delegation exchanges | 32 matching request/response pairs | Historical activity, not custom scheduler activation |
| Native compression and caching | Implementations inspected | No measured live tokens saved in this evidence set |

[Replay results](../evidence/reproduced-component-checks.json) · [Historical observations](../evidence/observations.json) · [Native optimization evidence](../evidence/hermes-native-optimization.json)

Do not present a percentage for token reduction or actual agent speed without comparable live measurements. Report each in a separate live test. Use `python3 optimization/tools/summarize.py` to recompute component totals.
