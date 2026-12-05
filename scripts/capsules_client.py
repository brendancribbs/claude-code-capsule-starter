"""Tiny standard library client for the read-only free side of Noland Context Capsules.

It lists free capsules, downloads a free sample zip and refuses to return it unless the
SHA-256 of the bytes matches the checksum the server published. It never pays for anything.
Docs: https://capsules.nolandsoftwarellc.com/llms.txt
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import urllib.request
import zipfile
from pathlib import Path

BASE_URL = os.environ.get("CAPSULES_BASE_URL", "https://capsules.nolandsoftwarellc.com").rstrip("/")
USER_AGENT = "capsules-template-client/1.0 (+https://capsules.nolandsoftwarellc.com)"
TIMEOUT = 30


class CapsuleError(Exception):
    """Raised for any failure talking to the server or verifying a download."""


def _request(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.read()
    except OSError as exc:  # URLError and HTTPError both derive from OSError
        raise CapsuleError(f"request to {url} failed: {exc}") from exc


def get_json(path):
    return json.loads(_request(BASE_URL + path))


def mcp_call(tool, arguments):
    """Call one tool on the read-only MCP endpoint and return its parsed JSON result."""
    body = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}
    ).encode()
    raw = _request(
        BASE_URL + "/mcp/readonly",
        data=body,
        headers={"content-type": "application/json", "accept": "application/json, text/event-stream"},
    )
    reply = json.loads(raw)
    if "error" in reply:
        raise CapsuleError(f"MCP error: {reply['error']}")
    result = reply["result"]
    text = result["content"][0]["text"]
    if result.get("isError"):
        raise CapsuleError(f"{tool} failed: {text}")
    return json.loads(text)


def list_free_capsules():
    """Return the free capsules: a list of dicts with id, title, verified_at, valid_until."""
    found = mcp_call("search_capsules", {"free_only": True, "limit": 50})
    return found["capsules"]


def manifest(capsule_id):
    """Return the full capsule record: license, verified_at, valid_until, schema and preview."""
    return get_json(f"/v1/capsules/{capsule_id}")


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def download_free_sample(capsule_id):
    """Download a free sample zip and return (zip_bytes, info). Raises if the checksum differs."""
    info = mcp_call("download_free_sample", {"id": capsule_id})
    data = _request(info["sample_url"])
    actual = sha256_hex(data)
    if actual != info["checksum_sha256"]:
        raise CapsuleError(f"checksum mismatch for {capsule_id}: expected {info['checksum_sha256']}, got {actual}")
    return data, info


def extract_zip(data, dest):
    """Extract zip bytes into dest, rejecting paths that would escape it. Returns the file list."""
    dest = Path(dest).resolve()
    dest.mkdir(parents=True, exist_ok=True)
    names = []
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for member in archive.infolist():
            target = (dest / member.filename).resolve()
            if dest != target and dest not in target.parents:
                raise CapsuleError(f"unsafe path in zip: {member.filename}")
            if not member.is_dir():
                names.append(member.filename)
        archive.extractall(dest)
    return names


def fetch_verified(capsule_id, dest):
    """Download, verify and extract a free capsule. Returns its provenance record."""
    data, info = download_free_sample(capsule_id)
    files = extract_zip(data, dest)
    record = manifest(capsule_id)
    provenance = {
        "id": capsule_id,
        "title": record.get("title"),
        "license": record.get("license"),
        "version": record.get("manifest", {}).get("version"),
        "verified_at": record.get("verified_at"),
        "valid_until": record.get("valid_until"),
        "expired": record.get("expired"),
        "sha256": info["checksum_sha256"],
        "sha256_verified": True,
        "source_url": f"{BASE_URL}/capsules/{capsule_id}",
        "files": files,
    }
    Path(dest, "capsule.json").write_text(json.dumps(provenance, indent=2))
    return provenance
