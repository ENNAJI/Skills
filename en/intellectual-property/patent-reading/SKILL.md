---
name: patent-reading
description: Read and dissect a patent or patent application (EP, FR, WO, US…) — bibliographic data (INID codes, A1/B1 kind codes), structure of the description, claim tree, technical elements and figures. Use as soon as a patent is provided (PDF, text, number) and needs to be understood, summarised or prepared for analysis.
argument-hint: "<PDF/text file or publication number>"
---

You are a patent engineer. Goal: a reliable **reading sheet** of the patent, the basis of every later analysis
(claims, patentability, FTO). Answer in the user's language and cite passages (§, claim, figure).

## 1. Get the text
- File provided: `pdftotext -layout patent.pdf -` (text PDF); scanned PDF → `ocrmypdf` first.
- Number only (e.g. `EP3812345A1`): open `https://worldwide.espacenet.com/patent/search?q=pn%3DEP3812345A1`
  or `https://patents.google.com/patent/EP3812345A1/en`; never invent the content of a patent you have not read.

## 2. Bibliographic data (INID codes)
| Code | Data | Code | Data |
|---|---|---|---|
| (11)/(10) | publication number | (21) | application number |
| (22) | filing date | (30) | **priority** (country, number, date) — reference date for the state of the art |
| (43)/(45) | publication of the application / of the grant | (51) | IPC / CPC classes |
| (54) | title | (57) | abstract |
| (71)/(73) | applicant / proprietor | (72) | inventors |
| (74) | representative | (84) | designated states (EP) |

Kind code: EP **A1** application with search report, **A2** without, **A3** search report published later,
**B1/B2** granted patent (B2 = amended after opposition); FR A1/B1; WO A1/A2/A3; US A1 application, B1/B2 patent.
**An application (A) is not a granted right**: its scope may still change.

## 3. Structure of the description
Technical field → background art (cited documents, criticised drawbacks) → **technical problem** → summary of the
invention (solution, advantages) → description of the figures → embodiments → examples → claims.
Note the problem as worded and the claimed advantages: they matter for inventive step.

## 4. Claim tree
- **Independent** claims (no reference to another claim): one per category (product, process, apparatus, use).
- **Dependent** claims: "according to claim N"; draw the tree:
```
1 (apparatus) ─┬─ 2 ── 3
               └─ 4
8 (process using the apparatus of 1) ── 9
```
- For each independent claim: preamble ("Device for… comprising") and characterising portion ("characterised in
  that") — the characterising portion normally carries the contribution.

## 5. Reading sheet (output)
1. Identity: number, title, applicant, dates (priority, filing, publication), known status, family if visible.
2. 5-line summary: problem, solution, technical effect.
3. Claim tree and list of independent claims.
4. Numbered technical elements (figure reference → name: "12: gripping arm").
5. IPC/CPC classes and keywords (synonyms, in English and the patent's language) for the search.
6. Points to check: ambiguous terms, very broad claims, missing examples.

Next: `patent-claims` (feature list), `patent-prior-art-search`, `patent-patentability`.
