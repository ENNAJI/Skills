---
name: article-revue-cible
description: Choisir la revue où soumettre un article — revues qui publient sur le sujet (script OpenAlex fourni — articles sur le thème, IF approché, indice h, DOAJ, APC), portée et lectorat, quartile SCImago/JCR, délais, coût, revues prédatrices (Think. Check. Submit.), stratégie de soumission en cascade. Utiliser avant une soumission ou pour régler la difficulté d'une review simulée.
argument-hint: "<sujet ou résumé de l'article> [contraintes : OA, délai, quartile]"
---

Tu conseilles un auteur. Réponds en français. Les indicateurs de citation ne disent rien de la qualité d'un
article donné : la **portée** de la revue et son **lectorat** passent d'abord.

## 1. Revues candidates (script, OpenAlex gratuit)
```bash
python3 ~/.claude/skills/article-revue-cible/scripts/revues_openalex.py "crack detection bridge UAV" --depuis 2021 -n 20
python3 ~/.claude/skills/article-revue-cible/scripts/revues_openalex.py "morphing wing" --oa     # accès ouvert DOAJ
```
Colonnes : articles publiés sur le thème, **IF≈** (citations moyennes à 2 ans d'OpenAlex, approximation du facteur
d'impact, pas le JCR officiel), indice h, DOAJ, APC affichés. Compléter avec les revues où publient les articles
les plus proches et celles citées dans la bibliographie de l'article.

## 2. Critères
| Critère | Où vérifier |
|---|---|
| Portée (« Aims & Scope »), types d'articles acceptés | site de la revue |
| Quartile, SJR | scimagojr.com (par catégorie) ; JCR si accès |
| Indexation | Scopus, Web of Science, DOAJ, MEDLINE |
| Délais (première décision, publication), taux d'acceptation | site, « journal insights » de l'éditeur |
| Coût (APC), accords de l'établissement (lecture-publication) | site, service documentation |
| Politique de préprint, données, IA générative | instructions aux auteurs |

## 3. Revues prédatrices (signaux)
Sollicitation par courriel, promesse de publication très rapide, comité éditorial invérifiable, faux facteur
d'impact, absence d'indexation réelle, APC cachés, titre imitant une revue connue. Vérifier avec
thinkchecksubmit.org, DOAJ, l'indexation Scopus/WoS réelle (pas celle annoncée).

## 4. Stratégie
Classer 3-5 revues : une ambitieuse, une réaliste, une sûre ; adapter le manuscrit (format, longueur, style de
références, lettre à l'éditeur expliquant l'adéquation à la portée). En cas de refus, réviser avant la suivante ;
proposer le transfert (cascade) si l'éditeur l'offre.

## 5. Sortie
Tableau classé (revue, adéquation à la portée, quartile, IF≈, délai, APC, risque), recommandation argumentée et
points du manuscrit à adapter. Suite : `article-review-simulee` avec la revue retenue.
