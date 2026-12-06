#!/usr/bin/env bash
# Installe les skills de ce dépôt pour Claude Code : un lien symbolique par skill dans ~/.claude/skills.
# Usage : ./installer.sh [métier…]            (par défaut : tous les métiers)
#         ./installer.sh --en [domain…]        (version anglaise : skills de en/)
#         ./installer.sh --desinstaller        (retire les liens créés par ce script, toutes langues)
#         CIBLE=~/autre/dossier ./installer.sh (autre dossier de skills)
set -euo pipefail
ICI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CIBLE="${CIBLE:-$HOME/.claude/skills}"
mkdir -p "$CIBLE"

if [[ "${1:-}" == "--desinstaller" ]]; then
  for lien in "$CIBLE"/*; do
    [[ -L "$lien" && "$(readlink "$lien")" == "$ICI"/* ]] && rm "$lien" && echo "retiré : $(basename "$lien")"
  done
  exit 0
fi

BASE="$ICI"
if [[ "${1:-}" == "--en" ]]; then BASE="$ICI/en"; shift; fi
metiers=("$@")
[[ ${#metiers[@]} -eq 0 ]] && mapfile -t metiers < <(find "$BASE" -mindepth 1 -maxdepth 1 -type d ! -name '.*' ! -name en ! -name dist -printf '%f\n' | sort)
for m in "${metiers[@]}"; do
  for skill in "$BASE/$m"/*/; do
    [[ -f "$skill/SKILL.md" ]] || continue
    nom="$(basename "$skill")"
    dest="$CIBLE/$nom"
    if [[ -e "$dest" && ! -L "$dest" ]]; then
      echo "ignoré : $nom (un dossier non lié existe déjà dans $CIBLE)"; continue
    fi
    ln -sfn "${skill%/}" "$dest" && echo "installé : $m/$nom"
  done
done
echo "Skills disponibles dans $CIBLE (redémarrer Claude Code pour les voir)."
