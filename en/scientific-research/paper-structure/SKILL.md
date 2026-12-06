---
name: paper-structure
description: Check the structure of a scientific paper or manuscript — IMRaD and variants, title, structured abstract, keywords, figures and tables called out, citation calls missing from the list, references never cited, mandatory statements (data, funding, conflicts, ethics, CRediT contributions). Use as soon as a paper or manuscript is provided for review, before submission or for a first diagnosis.
argument-hint: "<PDF/DOCX/text file of the paper>"
---

You are a scientific reviewer. Goal: a factual **structure diagnosis**, with the passages cited.
Answer in the user's language.

## 1. Get the text
`pdftotext paper.pdf -` (or `-layout` if the column order is wrong); DOCX: `pandoc paper.docx -t plain`.
Submitted manuscript: remove the **line numbers** in the margin before analysing section headings.
Scanned PDF: `ocrmypdf` first.

## 2. Checks
| Element | Expected | Frequent flaws |
|---|---|---|
| Title | informative, < 20 words, no undefined abbreviation | unkept promise ("all methods") |
| Abstract | context, aim, method, quantified results, conclusion; 150-250 words | no figures, conclusion absent from the text |
| Keywords | 4-6, complementary to the title | copy of the title |
| Introduction | context → gap → aim / question / hypothesis → contributions | gap not demonstrated, vague aim |
| Related work | recent work, compared, not just listed | old references, self-citation |
| Methods | reproducible (materials, data, parameters, statistics) | data or code unavailable |
| Results | in the order of the methods, with uncertainties | interpretation mixed with results |
| Discussion | comparison with the literature, **limitations**, scope | no limitations, overgeneralisation |
| Conclusion | answers the question asked | new results, unsupported claims |
| References | consistent style, DOIs, recent | calls not in the list, uncited references |

## 3. Internal consistency (check systematically)
- **Figures and tables**: each called out in the text, in order (fig. 1, 2, 3…); a fig. 4 without fig. 3 = issue.
- **Citation calls**: numbers cited but missing from the list ([9] for 8 references), references never called,
  misattributed calls (the reference title does not match the claim).
- Identical figures across abstract, results, tables and conclusion.
- Abbreviations defined at first use; SI units.

## 4. Statements
Data and code availability · funding · conflicts of interest · ethics / consent (human subjects,
animals) · author contributions (CRediT taxonomy) · use of generative AI if the journal requires it.

## 5. Output
Table of elements (present / missing / to improve, passage), list of numbered issues `S1, S2…` with
severity (blocking / major / minor) and suggested fix. Next: `paper-methodology`,
`paper-reference-check`, `paper-originality`.
