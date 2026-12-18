# Codespace mit Affinity auf dem PC

Claude Code laeuft im GitHub Codespace (Repo `antonma/keyboards`), Affinity auf Antons Windows-PC.
Der PC baut einen SSH-Rueckwaertstunnel auf; im Codespace leitet der Proxy-MCP `affinity`
(`mcp/affinity-proxy/`) alle `mcp__affinity__*`-Calls durch. Fehlt der Tunnel, meldet jeder Call sofort:
"Affinity nicht verbunden - auf dem PC scripts/affinity-connect.ps1 starten".

```
Codespace: Claude Code -> proxy (stdio) -> 127.0.0.1:6767 --SSH -R--> PC [::1]:6767 -> Affinity (SSE)
```

## Einmalig einrichten (PC)

1. `gh` installieren (`winget install GitHub.cli`), `gh auth login`, dann den Scope nachziehen:
   `gh auth refresh -h github.com -s codespace`
2. Desktop-Verknuepfung: Rechtsklick Desktop > Neu > Verknuepfung, Ziel:
   `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "D:\repos\GitHub\keyboards\scripts\affinity-connect.ps1"`
   Name: "Affinity -> Codespace". Das Fenster bleibt offen, solange der Tunnel steht.
3. Affinity-MCP bleibt in `~/.claude.json` unveraendert (direkte SSE-Konfig fuer lokales Claude Code).

## Einmalig einrichten (GitHub)

Codespace Secrets (github.com/settings/codespaces, Repo `antonma/keyboards` zuordnen):

| Secret | Wert |
|---|---|
| `CLAUDE_CODE_USE_FOUNDRY` | `1` |
| `ANTHROPIC_FOUNDRY_RESOURCE` | nur der Resource-Name (kein URL/Hostname); alternativ `ANTHROPIC_FOUNDRY_BASE_URL` = `https://<resource>.services.ai.azure.com/anthropic` |
| `ANTHROPIC_FOUNDRY_API_KEY` | Key aus dem Foundry-Portal (Endpoints and keys) |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` / `_SONNET_MODEL` / `_HAIKU_MODEL` | Deployment-Namen (laut Doku pinnen, sonst greift der eingebaute Default) |
| `SUPABASE_URL`, `SUPABASE_KEY` | Brain DB (`scripts/brain_write.py`, brain-db-Skill) |
| `IDEOGRAM_API_KEY` | `scripts/generate_artwork.py` |

Variablennamen gegen https://code.claude.com/docs/en/microsoft-foundry geprueft (2026-12-18).

## Ablauf pro Sitzung

1. Codespace starten (github.com/codespaces). Der Devcontainer installiert Python-Abhaengigkeiten,
   Claude Code und erzeugt `.mcp.json` (gitignored) aus `mcp/affinity-proxy/mcp.codespace.json`.
2. Im Codespace-Terminal `curl -s ifconfig.me` -> diese IP in der Foundry-Firewall eintragen (von Hand).
3. Auf dem PC Affinity starten, Datei oeffnen, dann die Verknuepfung "Affinity -> Codespace" doppelklicken.
   Das Skript prueft gh, Scope, Affinity auf `[::1]:6767`, sucht den laufenden Codespace und startet
   `gh codespace ssh -c <name> -- -R 6767:[::1]:6767 -N ...`.
4. Im Codespace `claude` starten und arbeiten. Beim ersten Start die Projekt-MCP-Freigabe bestaetigen,
   falls gefragt.
5. Ende: Foundry-Firewall-IP entfernen, Tunnel-Fenster schliessen (Strg+C), Codespace stoppen.

`.af`-Dateien und Exporte entstehen auf dem PC. Austausch mit dem Codespace per git
(Release-`.af` unter `templates/release/` via LFS; Arbeits-`.af` unter `templates/hersteller/` sind gitignored).
Affinity bearbeitet immer die auf dem PC geoeffnete Datei, nicht eine Kopie im Codespace.

## Skills (Repo ist oeffentlich -> nicht im Repo)

Das Repo ist `PUBLIC`. Skills werden deshalb nicht committed, sondern per Dotfiles-Repo geladen:

1. Privates Repo `antonma/dotfiles` mit `install.sh`, das nach `~/.claude/skills/` kopiert:
   `affinity-sdk`, `keycap-validator`, `brain-db` (nur SKILL.md + `scripts/`; der lokale Ordner ist ~4,5 GB
   gross, nicht komplett kopieren), `prototype-qc`, `ink-illustration-svg`, `svg-design`.
   Keine ALDI-Skills (aldi-pptx, deploy-workload, demand-intake, ...).
2. github.com/settings/codespaces > Dotfiles: "Automatically install dotfiles" fuer das Repo aktivieren.
3. Im Dotfiles-Repo keine Keys im Klartext; Supabase-URL/Key kommen aus den Codespace Secrets.

## Proxy pflegen

- Tool-Snapshot neu holen (PC, Affinity laeuft): `py -3 mcp/affinity-proxy/refresh_tools.py`
- Selbsttest (read-only): `py -3 mcp/affinity-proxy/selftest.py` (im Codespace bei laufendem Tunnel)
- Anderes Ziel: Env `AFFINITY_UPSTREAM_URL` (Default `http://127.0.0.1:6767/sse`).
- Der Proxy nutzt `mcp` 1.x (`requirements.txt`): Affinity sendet den Content-Type-Header doppelt
  (`text/event-stream, text/event-stream`), `mcp` 2.x lehnt das ab.
