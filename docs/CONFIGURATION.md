# Configuration reference

## Native versus custom behavior

| Area | Configuration or mechanism | Qualification |
|---|---|---|
| Local routing | Expected loopback endpoint | Isolated component check |
| Delegation | Native delegation setting present | Configuration presence, not proof of enforcement |
| MCP | Two server entries recorded | Names and credentials omitted |
| Context | Native compression, pruning and lean-tail support | Archived source capability |
| Stable prefixes | Native cache boundary and optional sibling warm-up | Upstream reference only |
| Custom scheduler | Independent reads overlap; write classified tasks serialize | Synthetic worker tests, not live import |

The component was verified against the collected original source. Native delegation and MCP observations remain separate from custom scheduler runtime activation. [Observations](../evidence/observations.json) and [native optimization sources](../evidence/hermes-native-optimization.json) supply the boundaries.

## Reuse the investigation

- Confirm your Hermes build and the supported local serving endpoint; do not expose an unauthenticated endpoint publicly.
- Review the current model context capacity and native context compression configuration; inspect effective settings before making changes.
- Measure cold/warm cache behavior on equivalent prompts, and separate engine cache effects from agent-side reductions.
- Classify independent reads and dependent or write-classified tasks before parallel execution; verify permissions and actual tool results separately.
- Run the [independent teaching demo](../demo/README.md) without live tools. The example is separate from the privately retained original component and must not be installed into Hermes.

Exact private config, MCP endpoints, prompt instructions, and credentials are not included. Live dispatch and permission enforcement remain unverified.
