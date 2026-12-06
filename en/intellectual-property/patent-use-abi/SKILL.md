---
name: patent-use-abi
description: Install and run ABI (patent analysis tool, github.com/ENNAJI/ABI) — full patent analysis in 8 steps (structure, invention and IPC, search, comparison, prior art, FTO, blocking points, summary) with Claude, Codex, the Anthropic API, OpenAI or Ollama, in a TUI or on the command line. Use when the user wants to run ABI, automate a patent analysis or work with its reports.
argument-hint: "<patent> [steps] [AI]"
---

ABI produces a complete patent analysis in Markdown, DOCX and HTML. Its interface and reports are in French.
**Each analysis uses the quota of the chosen AI** (Claude, Codex) or API credits: warn the user before running it.

## Installation
- Portable version: release at `https://github.com/ENNAJI/ABI/releases` → unzip → `abi.sh` (Linux),
  `abi.cmd` (Windows) or `ABI.command` (macOS).
- With uv: `uv tool install git+https://github.com/ENNAJI/ABI` then `abi --version`.

## Commands
```bash
abi                                  # text interface (TUI)
abi test                             # tests each AI (uses one small call)
abi config                           # creates/shows the configuration (keys masked)
abi -p claude-cli analyse patent.pdf                      # full analysis
abi analyse patent.pdf -e structure,invention,anteriorite # selected steps only
abi analyse patent.pdf -s ia,lens,ops -n 10 -o ~/Reports/patent1
```
AI (`-p`): `claude-cli`, `codex-cli`, `anthropic`, `openai`, `ollama` (local, no quota).
Sources (`-s`): `ia` (web search by Claude/Codex), `lens` (Lens.org token), `ops` (EPO OPS key).

## Steps and files
`01_analyse_structure` · `02_identification_invention` (keywords, IPC) · `03_recherche_documentaire` (search) ·
`04_comparaison_documents` (X/Y/A) · `05_analyse_anteriorite` (prior art) · `06_analyse_fto` ·
`07_blocages_ameliorations` (blocking points, improvements) · `08_rapport_synthese` (summary),
then `rapport_complet.{md,docx,html}` (full report).

## Working with the reports
- Check the documents cited by the AI (numbers, dates) before any use: `patent-prior-art-search`.
- Go further: claims (`patent-claims`), patentability (`patent-patentability`), FTO (`patent-fto`).
