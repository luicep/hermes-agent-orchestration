# Configuration and technical components

| Component | Identity and meaning |
|---|---|
| Agent framework | Hermes Agent; archived native source inspected; exact installed upstream commit not recovered |
| Local model | qwen4-unbound label in isolated fixture; real weights/revision not established |
| Context | 1,048,576 tokens in test fixture; not proof of effective server capacity |
| Native compression | Summarize old context, prune verbose tool outputs, preserve active head/tail |
| Lean tail | Retain recent conversation and recoverable stubs; archived capability, not measured live savings |
| Prompt cache boundary | Stable prefixes and optional sibling warm-up; upstream source |
| MCP | Two configured entries recorded; private servers and scopes withheld |
| Custom scheduler | Synthetic independent workers peak 2; write-classified peak 1 |
| Governance | GitHub versioned decisions, external approvals and receipts; private instructions withheld |

[Archived native implementation findings](../evidence/hermes-native-optimization.json) · [Observation limits](../evidence/observations.json) · [Public upstream configuration guidance](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/developer-guide/context-compression-and-caching.md)

Set compression based on the verified model limit, a reserved output budget, input growth and summarization cost. Do not equate the configured threshold with the actual compressed length. Check the deployed build's supported schema. Avoid sending protected context to remote summarizers without authorization. Exact active thresholds, cache hit metrics, build revision and active custom import remain unverified in the exported receipts.
