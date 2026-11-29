#!/usr/bin/env bash
# Crée un zip par skill dans dist/ (dossier du skill à la racine du zip), à téléverser dans claude.ai ou Claude Desktop
# (Paramètres › Fonctionnalités › Skills › Téléverser un skill).
set -euo pipefail
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
rm -rf "$ICI/dist" && mkdir -p "$ICI/dist"
for skill in "$ICI"/*/*/SKILL.md; do
  dir="$(dirname "$skill")"; nom="$(basename "$dir")"
  (cd "$(dirname "$dir")" && zip -qr "$ICI/dist/$nom.zip" "$nom" -x '*/__pycache__/*' '*.pyc')
  echo "dist/$nom.zip"
done
(cd "$ICI" && zip -qr dist/Skills-tous.zip ./*/*/SKILL.md ./*/*/scripts README.md installer.sh installer.ps1 -x '*/__pycache__/*')
echo "dist/Skills-tous.zip (dépôt complet, pour Claude Code)"
