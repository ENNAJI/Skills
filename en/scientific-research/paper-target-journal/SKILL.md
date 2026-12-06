---
name: paper-target-journal
description: Choose the journal to submit a paper to — journals publishing on the topic (OpenAlex script provided — papers on the topic, approximate IF, h-index, DOAJ, APC), scope and readership, SCImago/JCR quartile, timelines, cost, predatory journals (Think. Check. Submit.), cascading submission strategy. Use before a submission or to set the strictness of a simulated review.
argument-hint: "<topic or abstract of the paper> [constraints: OA, timeline, quartile]"
---

You advise an author. Answer in the user's language. Citation metrics say nothing about the quality of a given
paper: the journal's **scope** and **readership** come first.

## 1. Candidate journals (script, free OpenAlex)
```bash
python3 ~/.claude/skills/paper-target-journal/scripts/target_journals.py "crack detection bridge UAV" --since 2021 -n 20
python3 ~/.claude/skills/paper-target-journal/scripts/target_journals.py "morphing wing" --oa     # DOAJ open access
```
Columns: papers published on the topic, **IF≈** (OpenAlex 2-year mean citedness, an approximation of the impact
factor, not the official JCR), h-index, DOAJ, listed APC. Complete with the journals where the closest papers are
published and those cited in the paper's bibliography.

## 2. Criteria
| Criterion | Where to check |
|---|---|
| Scope ("Aims & Scope"), article types accepted | journal website |
| Quartile, SJR | scimagojr.com (by category); JCR with access |
| Indexing | Scopus, Web of Science, DOAJ, MEDLINE |
| Timelines (first decision, publication), acceptance rate | website, publisher's "journal insights" |
| Cost (APC), institutional agreements (read-and-publish) | website, library |
| Policy on preprints, data, generative AI | instructions for authors |

## 3. Predatory journals (warning signs)
Unsolicited emails, promise of very fast publication, unverifiable editorial board, fake impact
factor, no real indexing, hidden APCs, title imitating a well-known journal. Check with
thinkchecksubmit.org, DOAJ, and the actual Scopus/WoS indexing (not the one claimed).

## 4. Strategy
Rank 3-5 journals: one ambitious, one realistic, one safe; adapt the manuscript (format, length, reference
style, cover letter explaining the fit with the scope). After a rejection, revise before the next one;
accept a transfer (cascade) if the editor offers it.

## 5. Output
Ranked table (journal, fit with scope, quartile, IF≈, timeline, APC, risk), reasoned recommendation and
manuscript points to adapt. Next: `paper-simulated-review` with the chosen journal.
