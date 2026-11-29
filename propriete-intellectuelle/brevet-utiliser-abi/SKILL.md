---
name: brevet-utiliser-abi
description: Installer et piloter ABI (Analyse de Brevet d'Invention, github.com/ENNAJI/ABI) — analyse complète d'un brevet en 8 étapes (structure, invention et CIB, recherche, comparaison, antériorité, FTO, blocages, synthèse) avec Claude, Codex, l'API Anthropic, OpenAI ou Ollama, en TUI ou en ligne de commande. Utiliser quand l'utilisateur veut lancer ABI, automatiser une analyse de brevet ou exploiter ses rapports.
argument-hint: "<brevet> [étapes] [IA]"
---

ABI produit une analyse de brevet complète en Markdown, DOCX et HTML. **Chaque analyse consomme le quota de l'IA
choisie** (Claude, Codex) ou des crédits d'API : prévenir l'utilisateur avant de lancer.

## Installation
- Version portable : release sur `https://github.com/ENNAJI/ABI/releases` → décompresser → `abi.sh` (Linux),
  `abi.cmd` (Windows) ou `ABI.command` (macOS).
- Avec uv : `uv tool install git+https://github.com/ENNAJI/ABI` puis `abi --version`.

## Commandes
```bash
abi                                  # interface texte (TUI)
abi test                             # teste chaque IA (consomme un petit appel)
abi config                           # crée/affiche la configuration (clés masquées)
abi -p claude-cli analyse brevet.pdf                      # analyse complète
abi analyse brevet.pdf -e structure,invention,anteriorite # certaines étapes seulement
abi analyse brevet.pdf -s ia,lens,ops -n 10 -o ~/Rapports/brevet1
```
IA (`-p`) : `claude-cli`, `codex-cli`, `anthropic`, `openai`, `ollama` (local, sans quota).
Sources (`-s`) : `ia` (web pour Claude/Codex), `lens` (jeton Lens.org), `ops` (clé EPO OPS).

## Étapes et fichiers
`01_analyse_structure` · `02_identification_invention` (mots-clés, CIB) · `03_recherche_documentaire` ·
`04_comparaison_documents` (X/Y/A) · `05_analyse_anteriorite` · `06_analyse_fto` · `07_blocages_ameliorations` ·
`08_rapport_synthese`, puis `rapport_complet.{md,docx,html}`.

## Exploiter les rapports
- Vérifier les documents cités par l'IA (numéros, dates) avant tout usage : `brevet-recherche-anteriorite`.
- Approfondir : revendications (`brevet-revendications`), brevetabilité (`brevet-brevetabilite`), FTO (`brevet-fto`).
