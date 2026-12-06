# Skills — patent and scientific paper analysis

*[Version française](README.md)*

A set of *skills* for [Claude Code](https://claude.com/claude-code), grouped by profession, available in English
(`en/` folder) and in French. Each skill is a folder containing a `SKILL.md` (method, checklists, expected outputs)
and sometimes dependency-free Python scripts (standard library only) that query **free, keyless** sources (OpenAlex,
arXiv, Crossref, Espacenet / Google Patents / Lens links).

## Intellectual property — `en/intellectual-property/`

*patent engineers, IP counsel, inventors — companion to [ABI](https://github.com/ENNAJI/ABI)*

| Skill | Purpose | Script |
|---|---|---|
| [`patent-patentability`](en/intellectual-property/patent-patentability/SKILL.md) | Assess the patentability of an invention or the validity of a patent against the prior art |  |
| [`patent-fto`](en/intellectual-property/patent-fto/SKILL.md) | Freedom-to-operate (FTO) and infringement risk analysis |  |
| [`patent-reading`](en/intellectual-property/patent-reading/SKILL.md) | Read and dissect a patent or patent application (EP, FR, WO, US…) |  |
| [`patent-prior-art-search`](en/intellectual-property/patent-prior-art-search/SKILL.md) | Run a prior art search or patent watch | ✔ |
| [`patent-drafting`](en/intellectual-property/patent-drafting/SKILL.md) | Draft or improve a patent application |  |
| [`patent-claims`](en/intellectual-property/patent-claims/SKILL.md) | Analyse the claims of a patent |  |
| [`patent-use-abi`](en/intellectual-property/patent-use-abi/SKILL.md) | Install and run ABI (patent analysis tool, github.com/ENNAJI/ABI) |  |

## Scientific research — `en/scientific-research/`

*researchers, reviewers, editors, PhD students — companion to [AAS](https://github.com/ENNAJI/AAS)*

| Skill | Purpose | Script |
|---|---|---|
| [`paper-methodology`](en/scientific-research/paper-methodology/SKILL.md) | Assess the methodology, validity and reproducibility of a study |  |
| [`paper-originality`](en/scientific-research/paper-originality/SKILL.md) | Assess the originality and positioning of a paper |  |
| [`paper-literature-search`](en/scientific-research/paper-literature-search/SKILL.md) | Run a traceable scientific literature search | ✔ |
| [`paper-reviewer-response`](en/scientific-research/paper-reviewer-response/SKILL.md) | Write the response to reviewers and revise a manuscript |  |
| [`paper-simulated-review`](en/scientific-research/paper-simulated-review/SKILL.md) | Simulate the peer review of a manuscript |  |
| [`paper-target-journal`](en/scientific-research/paper-target-journal/SKILL.md) | Choose the journal to submit a paper to | ✔ |
| [`paper-structure`](en/scientific-research/paper-structure/SKILL.md) | Check the structure of a scientific paper or manuscript |  |
| [`paper-use-aas`](en/scientific-research/paper-use-aas/SKILL.md) | Install and run AAS (scientific paper analysis tool, github.com/ENNAJI/AAS) |  |
| [`paper-reference-check`](en/scientific-research/paper-reference-check/SKILL.md) | Check the bibliography of a paper | ✔ |

The French skills (`brevet-*`, `article-*`) live in `propriete-intellectuelle/` and `recherche-scientifique/`. Both
languages have distinct names, so they can be installed side by side.

## Typical workflow

- **Patent**: `patent-reading` → `patent-claims` → `patent-prior-art-search` → `patent-patentability` or `patent-fto`
  → `patent-drafting` (improvements). `patent-use-abi` automates the whole process with ABI.
- **Paper**: `paper-structure` → `paper-literature-search` → `paper-originality`, `paper-methodology`,
  `paper-reference-check` → `paper-target-journal` → `paper-simulated-review` → `paper-reviewer-response`.
  `paper-use-aas` automates the whole process with AAS.

## Installation

### Requirements
- **Claude Code** (CLI, desktop app or VS Code / JetBrains extension), or a **claude.ai** / **Claude Desktop**
  account with skills enabled.
- **Python 3.10+** for the scripts (standard library only, nothing to install) and an Internet connection for the
  sources (OpenAlex, arXiv, Crossref).
- Optional: `pdftotext` (package `poppler-utils` / `poppler`) to extract text from PDFs; `git`.

### Linux and macOS (Claude Code)
```bash
git clone https://github.com/ENNAJI/Skills.git ~/Skills
~/Skills/installer.sh --en                          # all English skills → links in ~/.claude/skills
~/Skills/installer.sh --en scientific-research      # or a single domain
```

### Windows (Claude Code)
In PowerShell (directory junctions: no administrator rights needed):
```powershell
git clone https://github.com/ENNAJI/Skills.git $HOME\Skills
powershell -ExecutionPolicy Bypass -File $HOME\Skills\installer.ps1 -English                         # all domains
powershell -ExecutionPolicy Bypass -File $HOME\Skills\installer.ps1 -English intellectual-property
```
Without git: download `Skills-all.zip` from the [Releases](https://github.com/ENNAJI/Skills/releases) page,
unzip it, then run `installer.ps1 -English` (or `installer.sh --en`) from the extracted folder.

### Manual installation (all platforms)
Copy a skill folder (for example `en/scientific-research/paper-structure/`) into `~/.claude/skills/`
(`%USERPROFILE%\.claude\skills\` on Windows). For a single project: `<project>/.claude/skills/`, committed with the
project to share it with the team.

### claude.ai and Claude Desktop
Download the zip of the skill you want from the [Releases](https://github.com/ENNAJI/Skills/releases) (one zip per
skill), then **Settings › Capabilities › Skills › Upload skill**. Scripts run in Claude's code environment: it must
have Internet access (OpenAlex, Crossref, arXiv).

### Check, update, uninstall
```bash
ls -l ~/.claude/skills                 # one link per skill pointing to this repository
git -C ~/Skills pull                   # update: the links point to the repository, nothing to reinstall
~/Skills/installer.sh --desinstaller   # removes the links, both languages (Windows: installer.ps1 -Desinstaller)
```
Restart Claude Code (or open a new session) after installing so that the skills are picked up.

## Usage

### Running a skill
- **Explicitly**: type `/` then the skill name, followed by the argument shown in the help:
  ```
  /patent-reading ~/Patents/EP3812345A1.pdf
  /paper-structure ~/Papers/manuscript.pdf
  /paper-reference-check ~/Papers/manuscript.pdf
  ```
- **Automatically**: describe the task in plain language; Claude loads the skill whose description matches.
  "Check the references of this manuscript and flag retracted papers" → `paper-reference-check`.
  "Could this product infringe patent EP… in Germany?" → `patent-fto`.

### Example sessions
**Patent analysis**
```
/patent-reading patent.pdf                     → reading sheet, claim tree
/patent-claims                                 → features 1.1, 1.2… of each independent claim
/patent-prior-art-search                       → queries and Espacenet / Google Patents / Lens links
/patent-patentability D1.pdf D2.pdf            → claim chart, novelty, inventive step, X/Y/A
/patent-drafting                               → reworded claims and fallbacks
```
**Paper review**
```
/paper-structure paper.pdf                     → issues S1, S2… (structure, figures, citations)
/paper-reference-check paper.pdf               → Crossref summary, fabricated or retracted references
/paper-methodology                             → EQUATOR checklist, issues M1, M2…
/paper-literature-search                       → related work (OpenAlex, arXiv)
/paper-originality                             → contributions, D/P/C overlaps
/paper-target-journal                          → ranked journals (IF≈, DOAJ, APC)
/paper-simulated-review Q1 3 reviewers         → reports and editor's decision
/paper-reviewer-response                       → point-by-point response letter
```
Skills hand over to each other: the output of one skill (feature list, papers found, issues) is the input of the
next one in the same conversation.

### With ABI and AAS
`patent-use-abi` and `paper-use-aas` install and run the [ABI](https://github.com/ENNAJI/ABI) and
[AAS](https://github.com/ENNAJI/AAS) applications, which automate the whole analysis and produce Markdown, DOCX and
HTML reports (their interface and reports are in French). **A full analysis uses the quota of the chosen AI**
(Claude, Codex) or API credits; the skills warn you before running it.

### Scripts alone (without Claude)
```bash
cd ~/Skills/en
python3 scientific-research/paper-reference-check/scripts/check_references.py refs.txt
python3 scientific-research/paper-literature-search/scripts/literature_search.py "crack detection UAV" --since 2020
python3 scientific-research/paper-target-journal/scripts/target_journals.py "morphing wing" --oa
python3 intellectual-property/patent-prior-art-search/scripts/prior_art_urls.py -c "drone|UAV" -c "battery swap" --before 2023-06-01
```
Each script shows its help with `--help` (on Windows: `python` instead of `python3`). Output is a Markdown table, or
`--json` for the bibliographic scripts. Option `--mailto address` (optional): OpenAlex / Crossref polite pool; no
address is sent by default.

### Troubleshooting
| Problem | Solution |
|---|---|
| The skill does not appear in `/` | restart Claude Code; check `ls -l ~/.claude/skills`; the `name` field of `SKILL.md` must match the folder name |
| "ignoré : un dossier non lié existe déjà" (skipped: an unlinked folder already exists) | a skill with the same name is already installed: rename or remove it, then rerun the installer |
| Script: `request to api.openalex.org failed` / error 429 | network or rate limit: try again later, add `--mailto` |
| Unreadable PDF or empty text | scanned PDF: `ocrmypdf input.pdf output.pdf`, then rerun |
| Windows: PowerShell script execution blocked | run with `powershell -ExecutionPolicy Bypass -File installer.ps1 -English` |

## Adding a domain or a skill

Create `en/<domain>/<skill-name>/SKILL.md` with a `name` header (identical to the folder name, unique across the
whole repository: prefix it by field) and a `description` (what the skill does and when to use it; avoid ": "
followed by a space, or quote the description), then rerun `installer.sh --en`; `./empaqueter.sh` builds the release
zips in `dist/`.

## Disclaimer

These skills assist analysis; they replace neither the opinion of a patent attorney or a lawyer (patentability,
freedom to operate) nor peer review.
