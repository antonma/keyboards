"""Selbsttest: startet den Proxy per stdio, listet Tools und ruft ein READ-ONLY-Tool.
  py -3 mcp/affinity-proxy/selftest.py [--upstream URL] [--tool NAME]
Ohne Tunnel/Affinity soll die Fehlermeldung sofort kommen (Zeit wird ausgegeben).
"""
import argparse
import io
import os
import sys
import time
from pathlib import Path

import anyio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = Path(__file__).resolve().parent


async def run(upstream, tool):
    env = dict(os.environ)
    if upstream:
        env["AFFINITY_UPSTREAM_URL"] = upstream
    params = StdioServerParameters(command=sys.executable, args=[str(HERE / "server.py")], env=env)
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            init = await s.initialize()
            print("instructions:", init.instructions)
            tools = (await s.list_tools()).tools
            print(f"tools/list: {len(tools)} Tools")
            for _ in range(2):  # zweiter Call prueft Wiederverwendung der Session
                t0 = time.time()
                res = await s.call_tool(tool, {})
                dt = time.time() - t0
                txt = " | ".join(getattr(c, "text", f"<{c.type}>") for c in res.content)
                print(f"call {tool}: isError={res.isError} {dt:.2f}s -> {txt[:160]!r}")


anyio.run(run, *(lambda a: (a.upstream, a.tool))(
    (lambda p: (p.add_argument("--upstream"), p.add_argument("--tool", default="list_sdk_documentation"), p.parse_args())[2])(
        argparse.ArgumentParser())))
