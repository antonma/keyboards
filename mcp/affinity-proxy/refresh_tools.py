"""Holt tools/list + Server-Instructions vom LIVE-Affinity-MCP und schreibt tools.json.

Auf dem PC ausfuehren (Affinity laeuft):  py -3 mcp/affinity-proxy/refresh_tools.py
Im Codespace bei laufendem Tunnel genauso (Default-Ziel 127.0.0.1:6767).
  --url URL   anderes Ziel (PC: http://localhost:6767/sse)
"""
import argparse
import asyncio
import io
import json
import sys
from pathlib import Path

import anyio
from mcp.client.session import ClientSession
from mcp.client.sse import sse_client

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
OUT = Path(__file__).resolve().parent / "tools.json"


async def run(url):
    async with sse_client(url) as (r, w):
        async with ClientSession(r, w) as s:
            init = await s.initialize()
            res = await s.list_tools()
            tools = [t.model_dump(mode="json", by_alias=True, exclude_none=True) for t in res.tools]
            tools.sort(key=lambda t: t["name"])
            return {"source": url, "instructions": getattr(init, "instructions", None) or s.instructions,
                    "tools": tools}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:6767/sse")
    a = ap.parse_args()
    try:
        data = anyio.run(run, a.url)
    except BaseException as e:  # noqa: BLE001
        print(f"FEHLER: {a.url} nicht erreichbar ({e!r}). Laeuft Affinity bzw. der Tunnel?")
        sys.exit(1)
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(data['tools'])} Tools -> {OUT}")
    for t in data["tools"]:
        print(" -", t["name"])


if __name__ == "__main__":
    main()
