---
name: paper-use-aas
description: Install and run AAS (scientific paper analysis tool, github.com/ENNAJI/AAS) — critical review in 9 steps (structure, contribution, literature search, comparison, originality, methodology, reference check with retractions, weaknesses, summary), simulated review, import by DOI or arXiv ID, exercises and MD/DOCX/PDF exports. Use when the user wants to run AAS, automate a paper analysis or work with its reports.
argument-hint: "<paper, DOI or arXiv ID> [steps] [AI]"
---

AAS produces a complete critical review of a paper. Its interface and reports are in French.
**Each analysis uses the quota of the chosen AI** (Claude, Codex) or API credits: warn the user before running it.
The OpenAlex, arXiv, Crossref and Semantic Scholar sources are free.

## Installation
- Portable version: release at `https://github.com/ENNAJI/AAS/releases` → unzip → `aas.sh` (Linux),
  `aas.cmd` (Windows) or `AAS.command` (macOS).
- With uv: `uv tool install git+https://github.com/ENNAJI/AAS` then `aas --version`.

## Commands
```bash
aas                                         # text interface (exercise history, review, recommendations)
aas test                                    # tests each AI
aas -p claude-cli analyse paper.pdf -s ia,openalex,arxiv -n 10
aas analyse 10.1371/journal.pone.0185809    # downloads the open access PDF then analyses it
aas analyse arXiv:1505.04597 -e structure,methodologie,references
aas analyse paper.pdf --no-verif -o ~/Reports/paper1
```
AI (`-p`): `claude-cli`, `codex-cli`, `anthropic`, `openai`, `ollama`. Sources (`-s`): `ia`, `openalex`,
`semantic_scholar`, `arxiv`, `crossref`. Steps (`-e`): `structure`, `contribution`, `recherche` (search),
`comparaison`, `originalite`, `methodologie`, `references`, `ameliorations` (weaknesses), `rapport` (summary).

## Files produced
`01_analyse_structure` … `09_rapport_synthese`, `rapport_complet.{md,docx,html}` (full report), `donnees.json`,
`recherche.json`. Exercises: `~/Documents/AAS/Exercices/ExerciceN (date)/` (Structure, Contenu, Analyse, Review,
Recommandation). Simulated review: Review tab of the TUI (target journal, reviewers, difficulty gauge).

## Working with the reports
Check the references suggested by the AI (`paper-reference-check`), go deeper into the methodology
(`paper-methodology`) or prepare the revision (`paper-reviewer-response`).
