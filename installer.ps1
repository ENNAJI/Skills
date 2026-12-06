# Installe les skills de ce dépôt pour Claude Code sous Windows (fonctionne aussi avec pwsh sous Linux/macOS).
# Un lien par skill dans %USERPROFILE%\.claude\skills : jonction sous Windows (sans droits administrateur),
# lien symbolique ailleurs.
# Usage : .\installer.ps1 [métier…]   |   .\installer.ps1 -English [domain…]   |   .\installer.ps1 -Desinstaller
#         $env:CIBLE = "D:\skills"; .\installer.ps1
param([switch]$Desinstaller, [switch]$English, [Parameter(ValueFromRemainingArguments = $true)][string[]]$Metiers)
$ErrorActionPreference = "Stop"
$Ici = $PSScriptRoot
$Cible = if ($env:CIBLE) { $env:CIBLE } else { Join-Path $HOME ".claude/skills" }
New-Item -ItemType Directory -Force -Path $Cible | Out-Null

if ($Desinstaller) {
    Get-ChildItem $Cible | Where-Object { $_.LinkType -and "$($_.Target)".StartsWith($Ici) } | ForEach-Object {
        $_.Delete(); Write-Host "retiré : $($_.Name)"
    }
    exit 0
}
$Base = if ($English) { Join-Path $Ici "en" } else { $Ici }
if (-not $Metiers) { $Metiers = Get-ChildItem $Base -Directory | Where-Object { $_.Name -notlike ".*" -and $_.Name -notin "dist", "en" } | ForEach-Object Name }
$Type = if ($IsWindows -or $env:OS -eq "Windows_NT") { "Junction" } else { "SymbolicLink" }
foreach ($m in $Metiers) {
    foreach ($skill in Get-ChildItem (Join-Path $Base $m) -Directory) {
        if (-not (Test-Path (Join-Path $skill.FullName "SKILL.md"))) { continue }
        $dest = Join-Path $Cible $skill.Name
        $item = Get-Item $dest -ErrorAction SilentlyContinue
        if ($item -and -not $item.LinkType) { Write-Host "ignoré : $($skill.Name) (un dossier non lié existe déjà)"; continue }
        if ($item) { $item.Delete() }
        New-Item -ItemType $Type -Path $dest -Target $skill.FullName | Out-Null
        Write-Host "installé : $m/$($skill.Name)"
    }
}
Write-Host "Skills disponibles dans $Cible (redémarrer Claude Code pour les voir)."
