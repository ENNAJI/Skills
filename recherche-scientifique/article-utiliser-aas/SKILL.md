---
name: article-utiliser-aas
description: Installer et piloter AAS (Analyse d'Article Scientifique, github.com/ENNAJI/AAS) — relecture critique en 9 étapes (structure, contribution, recherche bibliographique, comparaison, originalité, méthodologie, vérification des références avec rétractations, faiblesses, synthèse), review simulée, import par DOI ou arXiv, exercices et exports MD/DOCX/PDF. Utiliser quand l'utilisateur veut lancer AAS, automatiser une analyse d'article ou exploiter ses rapports.
argument-hint: "<article, DOI ou identifiant arXiv> [étapes] [IA]"
---

AAS produit une relecture critique complète d'un article. **Chaque analyse consomme le quota de l'IA choisie**
(Claude, Codex) ou des crédits d'API : prévenir l'utilisateur avant de lancer. Les sources OpenAlex, arXiv,
Crossref et Semantic Scholar sont gratuites.

## Installation
- Version portable : release sur `https://github.com/ENNAJI/AAS/releases` → décompresser → `aas.sh` (Linux),
  `aas.cmd` (Windows) ou `AAS.command` (macOS).
- Avec uv : `uv tool install git+https://github.com/ENNAJI/AAS` puis `aas --version`.

## Commandes
```bash
aas                                         # interface texte (historique des exercices, review, recommandations)
aas test                                    # teste chaque IA
aas -p claude-cli analyse article.pdf -s ia,openalex,arxiv -n 10
aas analyse 10.1371/journal.pone.0185809    # télécharge le PDF en accès ouvert puis l'analyse
aas analyse arXiv:1505.04597 -e structure,methodologie,references
aas analyse article.pdf --no-verif -o ~/Rapports/article1
```
IA (`-p`) : `claude-cli`, `codex-cli`, `anthropic`, `openai`, `ollama`. Sources (`-s`) : `ia`, `openalex`,
`semantic_scholar`, `arxiv`, `crossref`. Étapes (`-e`) : `structure`, `contribution`, `recherche`, `comparaison`,
`originalite`, `methodologie`, `references`, `ameliorations`, `rapport`.

## Fichiers produits
`01_analyse_structure` … `09_rapport_synthese`, `rapport_complet.{md,docx,html}`, `donnees.json`,
`recherche.json`. Exercices : `~/Documents/AAS/Exercices/ExerciceN (date)/` (Structure, Contenu, Analyse, Review,
Recommandation). Review simulée : onglet Review de la TUI (revue cible, reviewers, jauge de difficulté).

## Exploiter les rapports
Vérifier les références proposées par l'IA (`article-verification-references`), approfondir la méthodologie
(`article-methodologie`) ou préparer la révision (`article-reponse-reviewers`).
