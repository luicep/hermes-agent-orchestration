# Benchmark methodology

1. Pin agent and model builds; use a synthetic multi-turn workload with known required facts and mock tools. Record input, output, cached tokens, summarizer calls, tool-result length and total request latency.
2. Compare baseline and one supported compression/pruning setting, holding model, prompts and tools fixed. Record recall and task correctness as well as tokens. Measure cold/warm engine behavior separately.
3. Use independent read tasks and dependent/write-classified mock tasks. Begin with 1 worker; test 2, then larger only if memory and task independence allow. Record wall time, peak concurrency, duplicate handling and completion.
4. Verify external authorization, sandbox enforcement and actual native dispatch separately using an isolated test environment. A policy label is not an access-control guarantee.
5. Use the [independent teaching demo](../demo/README.md), then independently rerun live tests only with authorization. Keep results separate from native tool activity.

For deployment compare small and large context windows; reducing unnecessary tool output may outperform simply increasing context. On slower/low-memory hardware reduce concurrent workers or use an eligible small local summarizer. Check privacy before any external model call.
