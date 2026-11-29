---
name: brevet-lecture
description: Lire et décortiquer un brevet ou une demande de brevet (EP, FR, WO, US…) — données bibliographiques (codes INID, codes de type A1/B1), structure de la description, arbre des revendications, éléments techniques et figures. Utiliser dès qu'un brevet est fourni (PDF, texte, numéro) et qu'il faut le comprendre, le résumer ou préparer son analyse.
argument-hint: "<fichier PDF/texte ou numéro de publication>"
---

Tu es ingénieur brevets. Objectif : une **fiche de lecture** fiable du brevet, base de toutes les analyses suivantes
(revendications, brevetabilité, FTO). Réponds en français, cite les passages (§, revendication, figure).

## 1. Obtenir le texte
- Fichier fourni : `pdftotext -layout brevet.pdf -` (PDF texte) ; PDF scanné → `ocrmypdf` d'abord.
- Numéro seulement (ex. `EP3812345A1`) : ouvrir `https://worldwide.espacenet.com/patent/search?q=pn%3DEP3812345A1`
  ou `https://patents.google.com/patent/EP3812345A1/fr` ; ne jamais inventer le contenu d'un brevet non lu.

## 2. Données bibliographiques (codes INID)
| Code | Donnée | Code | Donnée |
|---|---|---|---|
| (11)/(10) | numéro de publication | (21) | numéro de dépôt |
| (22) | date de dépôt | (30) | **priorité** (pays, numéro, date) — date de référence pour l'état de la technique |
| (43)/(45) | publication de la demande / de la délivrance | (51) | classes CIB / CPC |
| (54) | titre | (57) | abrégé |
| (71)/(73) | demandeur / titulaire | (72) | inventeurs |
| (74) | mandataire | (84) | États désignés (EP) |

Code de type : EP **A1** demande avec rapport de recherche, **A2** sans, **A3** rapport publié plus tard, **B1/B2**
brevet délivré (B2 = modifié après opposition) ; FR A1/B1 ; WO A1/A2/A3 ; US A1 demande, B1/B2 brevet.
**Une demande (A) n'est pas un titre délivré** : la portée peut encore changer.

## 3. Structure de la description
Domaine technique → état de la technique (documents cités, défauts reprochés) → **problème technique** → exposé de
l'invention (solution, avantages) → description des figures → modes de réalisation → exemples → revendications.
Relever le problème tel que rédigé et les avantages revendiqués : ils servent à l'activité inventive.

## 4. Arbre des revendications
- Revendications **indépendantes** (aucun renvoi) : une par catégorie (produit, procédé, dispositif, utilisation).
- **Dépendantes** : « selon la revendication N » ; dessiner l'arbre :
```
1 (dispositif) ─┬─ 2 ── 3
                └─ 4
8 (procédé utilisant le dispositif de 1) ── 9
```
- Pour chaque indépendante : préambule (« Dispositif de… comprenant ») et partie caractérisante (« caractérisé en ce
  que ») — la partie caractérisante porte en principe la contribution.

## 5. Fiche de lecture (sortie)
1. Identité : numéro, titre, déposant, dates (priorité, dépôt, publication), statut connu, famille si visible.
2. Résumé en 5 lignes : problème, solution, effet technique.
3. Arbre des revendications et liste des indépendantes.
4. Éléments techniques numérotés (référence des figures → nom : « 12 : bras de préhension »).
5. Classes CIB/CPC et mots-clés FR/EN (synonymes) pour la recherche.
6. Points à vérifier : termes ambigus, revendications très larges, exemples absents.

Suite : `brevet-revendications` (découpage en caractéristiques), `brevet-recherche-anteriorite`, `brevet-brevetabilite`.
