"""Offline config checks always run. Live checks need CAPSULES_LIVE=1."""
import json
import os
import subprocess
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://capsules.nolandsoftwarellc.com/mcp/readonly"
LIVE = os.environ.get("CAPSULES_LIVE") == "1"

JSON_CONFIGS = {
    ".mcp.json": ("mcpServers", "url"),
    ".cursor/mcp.json": ("mcpServers", "url"),
    ".gemini/settings.json": ("mcpServers", "httpUrl"),
    ".vscode/mcp.json": ("servers", "url"),
    "configs/cline_mcp_settings.json": ("mcpServers", "url"),
}


class Configs(unittest.TestCase):
    def test_json_configs_point_at_the_readonly_endpoint(self):
        for name, (root_key, url_key) in JSON_CONFIGS.items():
            with self.subTest(config=name):
                data = json.loads((ROOT / name).read_text())
                self.assertEqual(data[root_key]["noland-context-capsules"][url_key], URL)

    def test_codex_toml(self):
        data = tomllib.loads((ROOT / ".codex/config.toml").read_text())
        self.assertEqual(data["mcp_servers"]["noland-context-capsules"]["url"], URL)

    def test_cline_uses_streamable_http(self):
        data = json.loads((ROOT / "configs/cline_mcp_settings.json").read_text())
        self.assertEqual(data["mcpServers"]["noland-context-capsules"]["type"], "streamableHttp")

    def test_slash_command_has_frontmatter(self):
        text = (ROOT / ".claude/commands/free-capsule.md").read_text()
        self.assertTrue(text.startswith("---\ndescription:"))

    def test_no_secrets_in_configs(self):
        for path in ROOT.rglob("*"):
            if path.is_file() and ".git" not in path.parts and path.suffix in {".json", ".toml", ".md"}:
                lowered = path.read_text().lower()
                for needle in ("authorization", "bearer ", "api_key", "apikey"):
                    self.assertNotIn(needle, lowered.replace("authorization header", ""), f"{path} mentions {needle}")


@unittest.skipUnless(LIVE, "set CAPSULES_LIVE=1 to run live checks")
class Live(unittest.TestCase):
    def test_check_connection_script_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_connection.py")], capture_output=True, text=True, timeout=120
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("sha256 verified", result.stdout)


if __name__ == "__main__":
    unittest.main()
