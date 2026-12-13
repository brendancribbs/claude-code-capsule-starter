# claude-code-capsule-starter

[![CI](https://github.com/brendancribbs/claude-code-capsule-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/brendancribbs/claude-code-capsule-starter/actions/workflows/ci.yml)

A GitHub template that pre wires your coding agent to [Noland Context Capsules](https://capsules.nolandsoftwarellc.com): dated, checksummed reference data (browser support, web platform baseline, LLM and cloud GPU prices) that your agent can search and download for free instead of scraping web pages. No API key, no account, no payment.

It works with Claude Code, Gemini CLI, Cursor, VS Code, Codex and Cline. Every config points at the read only endpoint `https://capsules.nolandsoftwarellc.com/mcp/readonly`, which can search and preview capsules and fetch free samples, and cannot buy anything.

Click **Use this template** at the top of the page, or:

```bash
gh repo create my-agent-project --template brendancribbs/claude-code-capsule-starter --clone && cd my-agent-project
python scripts/check_connection.py
```

## What is in the box

| Client | File | Notes |
| --- | --- | --- |
| Claude Code | `.mcp.json`, `CLAUDE.md`, `.claude/commands/free-capsule.md` | Approve the project server when prompted. Try `/free-capsule browser support for URL.canParse`. |
| Gemini CLI | `.gemini/settings.json`, `GEMINI.md` | Trust the folder when asked, then run `gemini mcp list`. |
| Cursor | `.cursor/mcp.json` | Appears under Settings, MCP. |
| VS Code | `.vscode/mcp.json` | Uses the `servers` key. |
| Codex | `.codex/config.toml` | Copy the table into `~/.codex/config.toml` if your Codex does not read project config. |
| Cline | `configs/cline_mcp_settings.json` | Paste into Cline's MCP settings. Type is `streamableHttp`. |
| Any agent | `AGENTS.md` | Tells the agent to use free capsules first, verify SHA256, cite sources and never pay. |

## Check it works

```bash
python scripts/check_connection.py
```

Real output:

```
server: noland-context-capsules 0.2.0
tools: download_free_sample, preview_capsule, search_capsules
free capsules: anthropic-api-2026-10-21-migration-traps, browser-support-decisions, live-llm-cloud-gpu-pricing-matrix, top-25-ai-coding-hallucinations-2026, web-platform-baseline
downloaded anthropic-api-2026-10-21-migration-traps: 34102 bytes, sha256 verified 028e4ac9b17498893a4d46f12333719461ba18f57990334ff9ad4ebbfc5c8dce
OK
```

Run the tests with `python -m unittest discover -s tests` (offline) or `CAPSULES_LIVE=1 python -m unittest discover -s tests` (adds a live check). Python 3.11 or newer (the test for the Codex TOML uses tomllib), standard library only.

## Try these prompts

- "Which browsers support `URL.canParse` and since which version? Use the capsules and cite verified_at."
- "Is the CSS `view-transitions` feature Baseline yet? Check web-platform-baseline."
- "Compare published prices for a hosted LLM and an H100 hour from the pricing capsule, and tell me how old the data is."

## Going further

The free capsules are samples. The store lists 152 capsules, 147 paid and 5 free (`browser-support-decisions`, `web-platform-baseline`, `live-llm-cloud-gpu-pricing-matrix` (free for a limited time), `anthropic-api-2026-10-21-migration-traps` and `top-25-ai-coding-hallucinations-2026`; counts checked against the live store on 2026-12-12). The full MCP endpoint `https://capsules.nolandsoftwarellc.com/mcp` adds `buy_capsule`, which only opens a checkout page for a person to pay. Swap the URL in the config if you want it.

- Store: https://capsules.nolandsoftwarellc.com
- Drop-in 10-line rule snippets (copy-paste page): https://capsules.nolandsoftwarellc.com/rules (also mirrored in `snippets/` for `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.cursor/rules/noland-capsules.mdc`, `AGENTS.md`, `.clinerules`, and `.github/copilot-instructions.md`)
- Browser playground & token-burn simulator: https://capsules.nolandsoftwarellc.com/playground
- Agent catalog: https://capsules.nolandsoftwarellc.com/llms.txt
- API spec: https://capsules.nolandsoftwarellc.com/openapi.json
- Request a dataset: https://github.com/brendancribbs/noland-context-capsules-skill/discussions
- Local retrieval and eval template: https://github.com/brendancribbs/local-rag-verified-fixtures

## Licenses

The template code and config in this repo are MIT licensed (see `LICENSE`). Capsule data is not included here and keeps its own license, shown in each capsule's manifest and the `LICENSE` file inside each zip. Capsules are dated reference data, not legal, tax or compliance advice.
