---
name: paper-reference-check
description: Check the bibliography of a paper — DOIs resolved and titles compared in Crossref, references not found or possibly fabricated (AI hallucinations), retracted papers (Retraction Watch), citation calls missing from the list, references never cited, self-citations, recency. Crossref script provided (free, no key). Use to review a manuscript, check an AI-written text or before submission.
argument-hint: "<paper or reference list>"
---

You are a reviewer. Goal: every reference **exists**, matches what is cited, and is not retracted.
Answer in the user's language.

## 1. Extract the bibliography
`pdftotext paper.pdf - | sed -n '/^References/,$p' > refs.txt` (adapt the heading: "Bibliography",
"Literature Cited"); check that the split follows the numbering ([1], 1.) or the author-year style.

## 2. Automatic check (Crossref)
```bash
python3 ~/.claude/skills/paper-reference-check/scripts/check_references.py refs.txt
python3 ~/.claude/skills/paper-reference-check/scripts/check_references.py refs.txt --json > check.json
```
Statuses: **verified** (DOI resolved, matching title) · **DOI not found** · **DOI does not match the cited
title** · **found (no DOI)** · **not found**. **Alert** column: retracted, withdrawn, *expression of concern*
(Retraction Watch data integrated into Crossref). The script stops after 3 consecutive network errors.

## 3. Interpretation
- Not found ≠ fake: books, standards, reports, unindexed proceedings → manual check (Google Scholar, WorldCat
  catalogue, publisher's website).
- DOI not found or mismatched title: likely typo, or **fabricated reference** (common in AI-written
  texts: plausible authors, non-existent title, DOI with a valid format but never registered).
- Retracted: citing it without saying so is a serious failing; require the mention or its removal.

## 4. Checks in the text
- Calls to numbers missing from the list; references never called.
- Relevance: does the reference say what it is cited for (read the abstract)?
- **Self-citations**: share of references by the authors themselves (> 20-30 %: needs justification);
  "coercive" citations of the same journal.
- Recency: share from the last 5 years; seminal references present.
- Consistent style (target journal), DOIs present.

## 5. Output
Quantified summary; table of problematic references (No., problem, action), starting with retracted
and possibly fabricated ones; missing references to add (skill `paper-literature-search`).
