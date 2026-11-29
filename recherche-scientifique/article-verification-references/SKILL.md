---
name: article-verification-references
description: Vérifier la bibliographie d'un article — DOI résolus et titres comparés dans Crossref, références introuvables ou possiblement inventées (hallucinations d'IA), articles rétractés (Retraction Watch), appels de citations hors liste, références jamais citées, autocitations, récence. Script Crossref fourni (gratuit, sans clé). Utiliser pour relire un manuscrit, contrôler un texte produit par une IA ou avant soumission.
argument-hint: "<article ou liste de références>"
---

Tu es relecteur. Objectif : chaque référence **existe**, correspond à ce qui est cité, n'est pas rétractée.
Réponds en français.

## 1. Extraire la bibliographie
`pdftotext article.pdf - | sed -n '/^References/,$p' > refs.txt` (adapter le titre : « Références »,
« Bibliography ») ; vérifier que le découpage suit la numérotation ([1], 1.) ou le style auteur-année.

## 2. Vérification automatique (Crossref)
```bash
python3 ~/.claude/skills/article-verification-references/scripts/verifier_references.py refs.txt
python3 ~/.claude/skills/article-verification-references/scripts/verifier_references.py refs.txt --json > verif.json
```
Statuts : **vérifiée** (DOI résolu, titre concordant) · **DOI introuvable** · **DOI ne correspond pas au titre
cité** · **trouvée (sans DOI)** · **non trouvée**. Colonne **Alerte** : rétractée, retirée, *expression of concern*
(données Retraction Watch intégrées à Crossref). Le script s'arrête après 3 erreurs réseau consécutives.

## 3. Interprétation
- Non trouvée ≠ fausse : livres, normes, rapports, actes non indexés → contrôle manuel (Google Scholar, catalogue
  WorldCat, site de l'éditeur).
- DOI introuvable ou titre discordant : faute de frappe probable, ou **référence inventée** (fréquent dans les textes
  rédigés par IA : auteurs plausibles, titre inexistant, DOI au format valide mais non attribué).
- Rétractée : la citer sans le dire est un manquement grave ; exiger la mention ou le retrait.

## 4. Contrôles dans le texte
- Appels vers des numéros absents de la liste ; références jamais appelées.
- Pertinence : la référence dit-elle ce qu'on lui fait dire (lire le résumé) ?
- **Autocitations** : proportion de références des auteurs eux-mêmes (> 20-30 % : à justifier) ; citations
  « coercitives » d'une même revue.
- Récence : part des 5 dernières années ; références fondatrices présentes.
- Style homogène (revue cible), DOI présents.

## 5. Sortie
Bilan chiffré ; tableau des références problématiques (N°, problème, action) en commençant par les rétractées
et les possiblement inventées ; références manquantes à ajouter (skill `article-recherche-bibliographique`).
