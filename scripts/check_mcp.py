#!/usr/bin/env python3
"""Check the MCP server declared in the plugin manifest (mcpServers): initialize, list the expected tools, and call each tool once."""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = {"answer_how_do_i", "search_guides", "find_courses", "find_funding", "find_phds",
            "find_research", "find_products", "find_consultants"}


def rpc(url: str, method: str, params: dict | None = None, rid: int = 1) -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}}).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "User-Agent": "greenai-plugin-checks", "MCP-Protocol-Version": "2025-06-18"})
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode()
    if text.startswith("event:") or text.startswith("data:"):
        text = next(l[5:] for l in text.splitlines() if l.startswith("data:"))
    return json.loads(text)


def main() -> int:
    servers = json.loads((ROOT / "plugins/greenai-guide/.claude-plugin/plugin.json").read_text())["mcpServers"]
    fails = 0
    for name, cfg in servers.items():
        url = cfg["url"]
        init = rpc(url, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                       "clientInfo": {"name": "greenai-plugin-checks", "version": "1"}})
        print(f"{name}: initialize ->", init["result"]["serverInfo"]["name"])
        tools = {t["name"] for t in rpc(url, "tools/list", rid=2)["result"]["tools"]}
        missing = EXPECTED - tools
        print(f"{name}: tools/list -> {len(tools)} tools" + (f", MISSING {sorted(missing)}" if missing else ""))
        fails += bool(missing)
        for i, tool in enumerate(sorted(EXPECTED & tools), 3):
            q = "cache" if tool in ("answer_how_do_i", "search_guides") else ""
            res = rpc(url, "tools/call", {"name": tool, "arguments": {"query": q, "limit": 2}}, rid=i)["result"]
            data = json.loads(res["content"][0]["text"])
            n = len(data.get("results", data.get("items", [])))
            ok = not res.get("isError") and n > 0
            fails += not ok
            print(f"{name}: {tool} -> {'ok' if ok else 'FAIL'} ({n} results)")
    print("mcp failures:", fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
