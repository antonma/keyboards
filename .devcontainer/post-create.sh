#!/usr/bin/env bash
# Einmalig nach Codespace-Erstellung: Abhaengigkeiten, Affinity-Proxy in .mcp.json eintragen.
set -euo pipefail
cd "$(dirname "$0")/.."

pip install --quiet -r requirements.txt
git lfs install --skip-repo 2>/dev/null || true

# .mcp.json nur im Codespace erzeugen (gitignored). Auf dem PC bleibt die direkte SSE-Konfig aktiv.
cp mcp/affinity-proxy/mcp.codespace.json .mcp.json

# Claude Code (user-level, nicht im Repo): Projekt-MCP freigeben + Affinity-Tools erlauben
python3 - <<'PY'
import json, pathlib
p = pathlib.Path.home() / ".claude" / "settings.json"
p.parent.mkdir(exist_ok=True)
s = json.loads(p.read_text()) if p.exists() else {}
s.setdefault("enabledMcpjsonServers", [])
if "affinity" not in s["enabledMcpjsonServers"]:
    s["enabledMcpjsonServers"].append("affinity")
allow = s.setdefault("permissions", {}).setdefault("allow", [])
if "mcp__affinity" not in allow:
    allow.append("mcp__affinity")
p.write_text(json.dumps(s, indent=2))
PY
echo "post-create fertig. Skills: siehe docs/codespace-affinity.md (Dotfiles)."
