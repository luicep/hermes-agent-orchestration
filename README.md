# Local AI Agent Orchestration

Adapted Hermes, an existing AI agent framework, to coordinate local language-model requests and tool-assisted workflows rather than treating every task as an isolated chat. The project connects the desktop interface, configured local inference service and native agent tools, and develops a separate scheduling component for independent and dependent work.

The engineering focused on task classification, concurrent independent work, duplicate prevention, integration boundaries and context efficiency. I also evaluated native Hermes mechanisms for compression, caching and tool discovery to understand where they can reduce unnecessary processing.

## System at a glance

![Native Hermes model and tool routes, separately tested scheduler concurrency and matched exchange counts](assets/engineering-overview.png)

Solid paths show the native integration architecture; the dashed enclosure marks a separately tested custom scheduling boundary, not confirmed live backend integration. Native compression and cache mechanisms were reviewed, rather than attributed to the custom component.

Matching responses do not establish successful operations. The scheduler tests used synthetic workers; live custom scheduler activation, permission enforcement and measured live cache savings remain unverified.

<details>
<summary>Recorded measurements and benchmark scope</summary>

| Recorded result | Meaning |
|---|---|
| **32/32 matched exchanges** | Historical native delegation calls with corresponding tool responses |
| **7/7 matched exchanges** | Historical native tool-interface (MCP) calls with corresponding responses |
| **7/7 checks passed** | Independently reproduced archived scheduler component tests |
| **2 vs 1 workers** | Peak concurrent synthetic independent vs write-classified workers |

</details>

## Project presentation

<p align="center">
  <a href="presentation/ai-agent-orchestration-case-study.pdf"><img src="assets/previews/01-cover.png" width="62%" alt="Open the project case study (PDF)"></a>
</p>

<p align="center"><a href="presentation/ai-agent-orchestration-case-study.pdf"><strong>Read the full case study (PDF)</strong></a></p>

## Engineering contributions

| Engineering area | Contribution |
|---|---|
| **Agent integration** | Adapt Hermes, route local model requests and inspect native tool/MCP behavior (Model Context Protocol connects AI with tools). |
| **Task scheduling** | Classify independent and dependent work, limit concurrency and avoid duplicate assignments. |
| **Context efficiency** | Evaluate native compression, tool-result pruning, stable prompt prefixes and cache-aware delegation. |
| **Software testing** | Reproduce archived component tests and distinguish simulated workers from historical native activity. |
| **Change management** | Document scope, integration boundaries and approved reusable decisions without claiming untested security enforcement. |

## Technical resources

| Purpose | Resources |
|---|---|
| **Reproduce and tune** | [Hardware-adaptive guide](optimization/README.md) · [Benchmarks](optimization/BENCHMARKS.md) · [Test methodology](optimization/METHODOLOGY.md) |
| **Configure and operate** | [Practical configuration](docs/CONFIGURATION.md) · [Configuration reference](optimization/CONFIGURATIONS.md) · [Engineering workflow and QA](docs/WORKFLOW.md) |
| **Inspect evidence** | [Technical results](findings/PROJECT_RESULTS.md) · [Evidence index](evidence/EVIDENCE_INDEX.md) · [Demonstration and verification](demo/README.md) |

I maintain planning, engineering standards and accepted decisions in GitHub. Each change is scoped against current requirements, validated and documented for reuse.

<details>
<summary>Detailed investigation, source references and supporting records</summary>

- [Detailed investigation (PDF)](presentation/technical-investigation.pdf)
- [Clickable sources and evidence links](references/SOURCES.md)
- [Community references and engineering decisions](references/COMMUNITY-REFERENCES.md)
- [Native Hermes optimization and upstream cache evaluation](evidence/hermes-native-optimization.json)
- [Historical observations](evidence/observations.json)

Run the packaged evidence check with Python 3:

```sh
python3 verify_evidence.py
```

This checks exported evidence, not an independent rerun of the historical production workload. The demonstrations identify what they actually execute. Private project content and exact proprietary instructions are withheld.

</details>
