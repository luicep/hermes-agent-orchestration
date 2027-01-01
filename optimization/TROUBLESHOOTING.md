# Troubleshooting

| Symptom | Inspect | Safe action |
|---|---|---|
| Context growth | Actual tokenizer count, tool output size and compressed history | Reduce irrelevant retrieved output; compare compression quality |
| Forgotten decisions | Summary retention and required facts | Restore authoritative document context; validate task accuracy |
| Slow parallel requests | Model concurrency, queue, device memory | Reduce workers, separate independent vs dependent work |
| Repeated action | Tool classification, duplicate controls and actual results | Use idempotent read operations; require external write approval |
| Tool unexpectedly changes state | Authorization/sandbox and actual tool scope | Stop and revoke unnecessary access; test in isolation |

Never rely on prompt text to enforce access boundaries. Do not publish exact active service endpoints, MCP server configuration, permission maps or private prompts.
