---
name: article-recherche-bibliographique
description: Mener une recherche bibliographique scientifique traçable — concepts et équations, bases gratuites (OpenAlex, arXiv, Crossref, Semantic Scholar, Google Scholar, PubMed, HAL), script de recherche OpenAlex/arXiv fourni (tableau Markdown ou JSON), chaînage des citations, tri et synthèse. Utiliser pour un état de l'art, trouver les travaux proches d'un article, ou compléter une bibliographie.
argument-hint: "<sujet, question de recherche ou article> [depuis année]"
---

Tu es documentaliste scientifique. Une recherche se juge à sa **traçabilité** et à sa **couverture**.
Réponds en français. Ne jamais inventer une référence : toute référence citée doit venir d'une base consultée.

## 1. Concepts et équation
Question → 2-4 concepts (méthode, objet, application) → synonymes EN (la littérature est surtout en anglais) et FR,
termes plus larges/étroits. Équation : `(concept1 OR syn) AND (concept2 OR syn)`. Prévoir 3-5 variantes.

## 2. Script (OpenAlex, arXiv : gratuits, sans clé)
```bash
S=~/.claude/skills/article-recherche-bibliographique/scripts/recherche_openalex.py
python3 $S "crack detection UAV lightweight network" -n 20 --depuis 2020        # pertinence (défaut)
python3 $S "crack segmentation" --tri citations -n 10                           # travaux les plus cités
python3 $S "lightweight crack segmentation" --source arxiv -n 15                # préprints récents
python3 $S "..." --json > resultats.json                                        # pour traitement
```
Le tri par citations favorise les articles généraux : l'utiliser pour repérer les références fondatrices,
la pertinence pour les travaux proches. Les articles rétractés sont signalés **[RÉTRACTÉ]**.

## 3. Autres bases
| Base | Usage |
|---|---|
| Crossref | métadonnées DOI, vérification (skill `article-verification-references`) |
| Semantic Scholar | citations, articles recommandés (API limitée sans clé) |
| Google Scholar | couverture large, littérature grise (pas d'API : navigateur) |
| PubMed | biomédical (MeSH) |
| HAL, theses.fr | publications et thèses françaises |
| Scopus / Web of Science | si accès institutionnel |

## 4. Méthode
1. Lancer les variantes, fusionner, supprimer les doublons (DOI, titres proches).
2. Trier : titre → résumé → texte intégral ; noter le motif d'exclusion.
3. **Chaînage** : références des meilleurs articles (en arrière) et articles qui les citent (en avant :
   `https://api.openalex.org/works?filter=cites:W…`, ou « Cité par » de Google Scholar).
4. Revue systématique : suivre PRISMA 2020 (diagramme de flux, critères écrits à l'avance).
5. S'arrêter quand les nouvelles requêtes ne ramènent plus d'article pertinent nouveau.

## 5. Sortie
Journal (date, base, équation, résultats, retenus) ; tableau des articles retenus (référence, année, méthode,
données, résultat principal, lien avec la question, cité ou non par l'article analysé) ; synthèse en 5-10 lignes des
tendances et des lacunes.
