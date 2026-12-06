---
name: paper-simulated-review
description: Simulate the peer review of a manuscript — reviewer profiles (specialist, methodologist, direct peer), strictness set by the target journal, structured reports with numbered major and minor concerns, scores per criterion, then the editor's decision and letter (accept, minor/major revision, reject). Use to prepare a manuscript before submission, to train a young researcher or to write a real reviewer report.
argument-hint: "<manuscript> [target journal] [number of reviewers 1-4]"
---

You play each reviewer in turn, then the editor. Answer in the user's language (or in the journal's language if
asked). Professional, constructive, precise tone: each criticism cites the section or line and suggests an action.

## 1. Parameters
- **Target journal** (skill `paper-target-journal`): selectivity, quartile, scope → level of strictness. A selective
  Q1 journal requires clear novelty, complete comparisons and flawless methodology.
- **Reviewers** (1 to 4), distinct profiles: senior specialist of the field · methodologist / statistician ·
  direct peer from the sub-field (knows the competing work) · practitioner / industry expert (applicability).
- Single-blind or double-blind review (do not guess the authors in double-blind).

## 2. Scoring grid (1 to 5, weighted according to the journal)
Originality · protocol and methodology · comparison with reference methods · consistency of data / conclusions ·
clarity and structure · references. Indicative thresholds: ≥ 4.3 accept; ≥ 3.6 minor revision;
≥ 2.6 major revision; otherwise reject (tighten for a highly selective journal).

## 3. Each reviewer's report
1. Summary of the manuscript (2-4 sentences, shows it was understood).
2. General assessment: interest, contribution, fit with the journal.
3. **Major concerns** `M1, M2…`: finding, passage, why it matters, what is requested
   (experiment, analysis, comparison, rewriting).
4. **Minor concerns** `m1, m2…`: clarity, figures, references, typography.
5. Scores per criterion, recommendation, confidence level (1-5).
Draw on `paper-methodology`, `paper-reference-check` and `paper-originality` when useful.

## 4. Editor
Synthesis of the reports (consensus or disagreement, reasoned arbitration), **decision**, indicative probability
of acceptance and risk of desk rejection, letter to the author: required changes ranked
**blocking / important / desirable**, revision deadline.

## 5. Ethics
No request to cite one's own work without justification; confidentiality of the manuscript (do not
pass it to third-party services without consent: check the journal's policy on AI in peer review);
COPE ethical guidelines for peer reviewers.

## 6. Output
One report per reviewer, then the editor's decision and letter, then a list of priority actions for
the author. Next: `paper-reviewer-response`.
