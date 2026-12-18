"""Affinity-Proxy-MCP (stdio).

Laeuft im Codespace und reicht Tool-Calls ueber den SSH-Rueckwaertstunnel an das Affinity-MCP
auf Antons PC durch (Standard: http://127.0.0.1:6767/sse). Die Tool-Liste kommt aus tools.json
(Snapshot), damit mcp__affinity__* auch ohne Tunnel sichtbar ist. Refresh: refresh_tools.py.

Env:
  AFFINITY_UPSTREAM_URL   Ziel (Default http://127.0.0.1:6767/sse)
"""
import asyncio
import json
import os
import sys
from pathlib import Path
from urllib.parse import urlparse

import anyio
import mcp.types as types
from mcp.client.session import ClientSession
from mcp.client.sse import sse_client
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

HERE = Path(__file__).resolve().parent
UPSTREAM = os.environ.get("AFFINITY_UPSTREAM_URL", "http://127.0.0.1:6767/sse")
NOT_CONNECTED = ("Affinity nicht verbunden – auf dem PC scripts/affinity-connect.ps1 starten "
                 f"(Ziel {UPSTREAM}).")
CONNECT_TIMEOUT = 10  # Sekunden fuer SSE-Handshake, nachdem der Port erreichbar ist


def log(msg):
    print(f"[affinity-proxy] {msg}", file=sys.stderr, flush=True)


def load_snapshot():
    data = json.loads((HERE / "tools.json").read_text(encoding="utf-8"))
    tools = [types.Tool.model_validate(t) for t in data["tools"]]
    return data.get("instructions"), tools


async def port_open(url, timeout=2.0):
    """Schneller TCP-Check, damit ein fehlender Tunnel sofort meldet statt zu haengen."""
    u = urlparse(url)
    host, port = u.hostname, u.port or (443 if u.scheme == "https" else 80)
    try:
        _, w = await asyncio.wait_for(asyncio.open_connection(host, port), timeout)
        w.close()
        return True
    except (OSError, asyncio.TimeoutError):
        return False


class Upstream:
    """Haelt eine lazy aufgebaute Session zum Affinity-MCP; baut bei Abbruch neu auf."""

    def __init__(self):
        self.session = None
        self._task = None
        self._closed = None
        self._lock = asyncio.Lock()

    async def _owner(self, ready):
        try:
            async with sse_client(UPSTREAM) as (r, w):
                async with ClientSession(r, w) as s:
                    await s.initialize()
                    self.session = s
                    self._closed = asyncio.Event()
                    ready.set_result(True)
                    await self._closed.wait()
        except BaseException as e:  # noqa: BLE001 - Cancel/ExceptionGroup gleich behandeln
            if not ready.done():
                ready.set_exception(RuntimeError(repr(e)))
            if isinstance(e, asyncio.CancelledError):
                raise
        finally:
            self.session = None

    async def get(self):
        async with self._lock:
            if self.session is not None and self._task and not self._task.done():
                return self.session
            if not await port_open(UPSTREAM):
                raise ConnectionError("port closed")
            ready = asyncio.get_running_loop().create_future()
            self._task = asyncio.create_task(self._owner(ready))
            await asyncio.wait_for(ready, CONNECT_TIMEOUT)
            log("Upstream verbunden")
            return self.session

    def drop(self):
        if self._closed is not None:
            self._closed.set()
        self.session = None


def error_result(text):
    return types.CallToolResult(content=[types.TextContent(type="text", text=text)], isError=True)


async def main():
    instructions, tools = load_snapshot()
    up = Upstream()

    async def on_list_tools():
        return tools

    async def on_call_tool(name, arguments):
        try:
            session = await up.get()
        except Exception as e:  # noqa: BLE001
            log(f"Upstream nicht erreichbar: {e!r}")
            return error_result(NOT_CONNECTED)
        try:
            return await session.call_tool(name, arguments or {})
        except Exception as e:  # noqa: BLE001 - Tunnel mitten im Call abgebrochen
            log(f"Call {name} fehlgeschlagen: {e!r}")
            up.drop()
            return error_result(NOT_CONNECTED + f" (Verbindung waehrend {name} abgebrochen: {type(e).__name__})")

    server = Server("affinity", instructions=instructions)
    server.list_tools()(on_list_tools)
    server.call_tool(validate_input=False)(on_call_tool)
    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


if __name__ == "__main__":
    anyio.run(main)
