#!/usr/bin/env bash
# Crée un zip par skill dans dist/ (dossier du skill à la racine du zip), à téléverser dans claude.ai ou Claude Desktop
# (Paramètres › Fonctionnalités › Skills › Téléverser un skill).
set -euo pipefail
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
rm -rf "$ICI/dist" && mkdir -p "$ICI/dist"
for skill in "$ICI"/*/*/SKILL.md "$ICI"/en/*/*/SKILL.md; do
  dir="$(dirname "$skill")"; nom="$(basename "$dir")"
  (cd "$(dirname "$dir")" && zip -qr "$ICI/dist/$nom.zip" "$nom" -x '*/__pycache__/*' '*.pyc')
  echo "dist/$nom.zip"
done
(cd "$ICI" && zip -qr dist/Skills-tous.zip ./*/*/SKILL.md ./*/*/scripts ./en README.md README.en.md installer.sh installer.ps1 -x '*/__pycache__/*')
cp "$ICI/dist/Skills-tous.zip" "$ICI/dist/Skills-all.zip"
echo "dist/Skills-tous.zip = dist/Skills-all.zip (dépôt complet FR + EN, pour Claude Code)"
