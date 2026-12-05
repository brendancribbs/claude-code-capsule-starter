# Architecture

This repo is configuration, not an app. Each client config file points at the same hosted, read only MCP endpoint, `https://capsules.nolandsoftwarellc.com/mcp/readonly`, which offers `search_capsules`, `preview_capsule` and `download_free_sample`. `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` tell the agent how to use it: free capsules first, verify SHA256, cite `verified_at`, never pay.

`scripts/check_connection.py` is the only code. It speaks JSON RPC to the endpoint through `scripts/capsules_client.py` (the only module that uses the network), downloads one free capsule and verifies its SHA256. `tests/` parse every config offline and, with `CAPSULES_LIVE=1`, run the script against the live server.

Known debt: Claude Code, Cursor, VS Code, Codex and Cline configs are validated by parsing and by the live script. Only the Gemini CLI connection has been exercised in a real client.
