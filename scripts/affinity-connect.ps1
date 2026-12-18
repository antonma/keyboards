<#
.SYNOPSIS
  Verbindet das lokale Affinity-MCP (Port 6767) per SSH-Rueckwaertstunnel mit dem Codespace.
.DESCRIPTION
  Pruefungen: gh installiert + angemeldet (Scope "codespace"), Affinity lauscht auf [::1]:6767,
  laufender Codespace des Repos. Danach laeuft der Tunnel im Vordergrund.
  Strg+C oder Fenster schliessen trennt die Verbindung.
  Affinity lauscht NUR auf IPv6-Loopback -> Ziel ist explizit [::1].
#>
param(
    [string]$Repo = 'antonma/keyboards',
    [int]$Port = 6767,
    [string]$Codespace = ''
)
$ErrorActionPreference = 'Stop'

function Fail($msg) {
    Write-Host ''
    Write-Host "FEHLER: $msg" -ForegroundColor Red
    if ($Host.Name -eq 'ConsoleHost') { Read-Host 'Enter zum Schliessen' | Out-Null }
    exit 1
}

# 1. gh vorhanden und angemeldet
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Fail 'GitHub CLI (gh) nicht gefunden. Installieren: winget install GitHub.cli'
}
$authOut = (& gh auth status 2>&1 | Out-String)
if ($LASTEXITCODE -ne 0) { Fail "gh ist nicht angemeldet. Ausfuehren: gh auth login`n$authOut" }
if ($authOut -notmatch "(?i)codespace") {
    Fail "gh-Token hat keinen Scope 'codespace'. Ausfuehren: gh auth refresh -h github.com -s codespace"
}

# 2. Affinity lauscht auf [::1]:Port?
$tcp = New-Object System.Net.Sockets.TcpClient([System.Net.Sockets.AddressFamily]::InterNetworkV6)
try {
    $ok = $tcp.ConnectAsync([System.Net.IPAddress]::IPv6Loopback, $Port).Wait(2000)
} catch { $ok = $false } finally { $tcp.Dispose() }
if (-not $ok) { Fail "Affinity lauscht nicht auf [::1]:$Port. Affinity starten (MCP-Server aktiv?) und erneut versuchen." }
Write-Host "Affinity lauscht auf [::1]:$Port." -ForegroundColor Green

# 3. Codespace suchen
if (-not $Codespace) {
    $json = & gh codespace list --repo $Repo --json name,displayName,state 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { Fail "gh codespace list fehlgeschlagen:`n$json" }
    $all = @($json | ConvertFrom-Json)
    $running = @($all | Where-Object { $_.state -eq 'Available' })
    if ($running.Count -eq 0) {
        $hint = if ($all.Count) { "Vorhanden, aber nicht gestartet: " + (($all | ForEach-Object { "$($_.displayName) [$($_.state)]" }) -join ', ') } else { 'Kein Codespace fuer dieses Repo vorhanden.' }
        Fail "Kein laufender Codespace fuer $Repo. Zuerst auf github.com/codespaces starten.`n$hint"
    }
    if ($running.Count -eq 1) { $Codespace = $running[0].name }
    else {
        Write-Host 'Mehrere laufende Codespaces:'
        for ($i = 0; $i -lt $running.Count; $i++) { Write-Host ("  [{0}] {1} ({2})" -f ($i + 1), $running[$i].displayName, $running[$i].name) }
        $n = [int](Read-Host 'Nummer')
        if ($n -lt 1 -or $n -gt $running.Count) { Fail 'Ungueltige Auswahl.' }
        $Codespace = $running[$n - 1].name
    }
}

# 4. Tunnel (Vordergrund)
Write-Host "Verbinde mit Codespace $Codespace ..."
Write-Host "Tunnel steht, sobald keine Fehlermeldung kommt:  Codespace 127.0.0.1:$Port  ->  PC [::1]:$Port" -ForegroundColor Green
Write-Host 'VERBUNDEN, solange dieses Fenster offen ist. Strg+C oder Fenster schliessen trennt.' -ForegroundColor Green
& gh codespace ssh -c $Codespace -- -R "${Port}:[::1]:${Port}" -N -o ServerAliveInterval=30 -o ExitOnForwardFailure=yes
$code = $LASTEXITCODE
Write-Host ''
if ($code -ne 0) { Fail "Tunnel beendet (Exit $code). Haeufige Ursache: Port $Port im Codespace belegt, sshd-Feature fehlt oder Codespace gestoppt." }
Write-Host 'Getrennt.'
