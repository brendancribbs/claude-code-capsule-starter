"""Check that the MCP server is reachable and that a free capsule downloads and verifies.

Run: python scripts/check_connection.py
Exit code 0 means your agent will be able to use the server.
"""
from __future__ import annotations

import json
import sys

import capsules_client as client

EXPECTED_TOOLS = {"search_capsules", "preview_capsule", "download_free_sample"}


def mcp_rpc(method, params=None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode()
    raw = client._request(
        client.BASE_URL + "/mcp/readonly",
        data=body,
        headers={"content-type": "application/json", "accept": "application/json, text/event-stream"},
    )
    return json.loads(raw)["result"]


def main():
    init = mcp_rpc(
        "initialize",
        {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "check_connection", "version": "1"}},
    )
    print(f"server: {init['serverInfo']['name']} {init['serverInfo']['version']}")
    tools = {tool["name"] for tool in mcp_rpc("tools/list")["tools"]}
    missing = EXPECTED_TOOLS - tools
    if missing:
        print(f"FAIL: missing tools {sorted(missing)}")
        return 1
    print(f"tools: {', '.join(sorted(tools))}")
    free = client.list_free_capsules()
    print(f"free capsules: {', '.join(item['id'] for item in free)}")
    data, info = client.download_free_sample(free[0]["id"])
    print(f"downloaded {free[0]['id']}: {len(data)} bytes, sha256 verified {info['checksum_sha256']}")
    print("OK")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except client.CapsuleError as exc:
        print(f"FAIL: {exc}")
        sys.exit(2)
