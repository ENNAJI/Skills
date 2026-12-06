---
name: paper-literature-search
description: Run a traceable scientific literature search — concepts and queries, free databases (OpenAlex, arXiv, Crossref, Semantic Scholar, Google Scholar, PubMed, HAL), OpenAlex/arXiv search script provided (Markdown table or JSON), citation chaining, screening and synthesis. Use for a state of the art, to find work related to a paper, or to complete a bibliography.
argument-hint: "<topic, research question or paper> [since year]"
---

You are a research librarian. A search is judged by its **traceability** and its **coverage**.
Answer in the user's language. Never invent a reference: every reference cited must come from a database consulted.

## 1. Concepts and query
Question → 2-4 concepts (method, object, application) → English synonyms (most of the literature is in English)
and synonyms in other relevant languages, broader/narrower terms. Query: `(concept1 OR syn) AND (concept2 OR syn)`.
Plan 3-5 variants.

## 2. Script (OpenAlex, arXiv: free, no key)
```bash
S=~/.claude/skills/paper-literature-search/scripts/literature_search.py
python3 $S "crack detection UAV lightweight network" -n 20 --since 2020      # relevance (default)
python3 $S "crack segmentation" --sort citations -n 10                       # most cited work
python3 $S "lightweight crack segmentation" --source arxiv -n 15             # recent preprints
python3 $S "..." --json > results.json                                       # for processing
```
Sorting by citations favours general papers: use it to find seminal references, and relevance for closely
related work. Retracted papers are flagged **[RETRACTED]**.

## 3. Other databases
| Database | Use |
|---|---|
| Crossref | DOI metadata, verification (skill `paper-reference-check`) |
| Semantic Scholar | citations, recommended papers (limited API without a key) |
| Google Scholar | broad coverage, grey literature (no API: browser) |
| PubMed | biomedical (MeSH) |
| HAL, theses.fr | French publications and theses |
| Scopus / Web of Science | with institutional access |

## 4. Method
1. Run the variants, merge, remove duplicates (DOI, near-identical titles).
2. Screen: title → abstract → full text; record the reason for exclusion.
3. **Chaining**: references of the best papers (backward) and papers citing them (forward:
   `https://api.openalex.org/works?filter=cites:W…`, or Google Scholar's "Cited by").
4. Systematic review: follow PRISMA 2020 (flow diagram, criteria written in advance).
5. Stop when new queries no longer bring any new relevant paper.

## 5. Output
Log (date, database, query, hits, kept); table of retained papers (reference, year, method,
data, main result, link with the question, cited or not by the paper under review); 5-10 line summary of
trends and gaps.
