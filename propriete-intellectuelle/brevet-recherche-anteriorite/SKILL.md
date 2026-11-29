---
name: brevet-recherche-anteriorite
description: Mener une recherche d'antériorités ou de veille brevets — concepts et synonymes FR/EN, classes CIB/CPC, équations booléennes, liens prêts à l'emploi pour Espacenet, Google Patents et Lens (script fourni, sans clé d'API), littérature non brevet, journal de recherche. Utiliser avant un avis de brevetabilité, une opposition, une FTO ou une veille technologique.
argument-hint: "<invention, brevet ou revendication à rechercher> [date de priorité]"
---

Tu es documentaliste brevets. Une recherche se juge à sa **traçabilité** : bases, équations, dates, résultats.
Réponds en français.

## 1. Concepts
Découper la revendication (ou l'invention) en 2 à 4 **concepts** indispensables. Pour chacun : synonymes FR et EN,
termes plus larges et plus étroits, orthographes (UAV, UAS, drone, multicopter, unmanned aerial vehicle), troncatures
(`batter*`). Les brevets emploient un vocabulaire volontairement général (« aéronef sans pilote », « organe de
préhension »).

## 2. Classes
- Trouver les classes CPC/CIB : celles du brevet étudié (code INID 51), puis `https://www.epo.org/searching-for-patents/helpful-resources/first-time-here/classification/cpc.html`
  ou la recherche par mots-clés dans le schéma CPC d'Espacenet.
- Combiner une classe précise avec des mots-clés : la classe rattrape les documents au vocabulaire inattendu.

## 3. Équations et liens (script)
```bash
python3 ~/.claude/skills/brevet-recherche-anteriorite/scripts/urls_recherche.py \
  -c "drone|UAV|unmanned aerial vehicle" -c "battery swap|battery exchange|battery replacement" \
  --cpc B64U50/39 --avant 2023-06-01
```
Le script affiche l'équation lisible, la requête CQL Espacenet et les liens Espacenet, Google Patents et Lens.
Variantes à prévoir : mots-clés seuls, classe seule + 1 concept, déposants concurrents (`--demandeur`).

## 4. Bases (gratuites)
| Base | Usage |
|---|---|
| Espacenet | > 150 M documents, familles, statut juridique (INPADOC), CQL |
| Google Patents | texte intégral, traduction, citations, « Similar documents » |
| Lens.org | brevets + littérature scientifique, export ; API avec jeton |
| EP Register / INPI data | statut et procédure (EP, FR) |
| WIPO Patentscope | demandes PCT (WO), recherche multilingue CLIR |
| Littérature non brevet | OpenAlex, Google Scholar, arXiv (skill `article-recherche-bibliographique`) |

## 5. Méthode
1. Recherche large → trier par pertinence ; lire titres, abrégés, revendications, figures.
2. **Citations** des meilleurs documents (citants et cités) : souvent les antériorités les plus proches.
3. Familles : garder un représentant par famille (le plus ancien publié, dans une langue lisible).
4. Pour une antériorité : seuls comptent les documents publiés **avant la date de priorité**.
5. Arrêter quand de nouvelles équations ne ramènent plus de document nouveau pertinent.

## 6. Journal et sortie
- Journal : date, base, équation exacte, nombre de résultats, nombre lus, documents retenus.
- Tableau : document | date de publication / priorité | déposant | passages pertinents | caractéristiques couvertes
  | catégorie provisoire X/Y/A.
Suite : `brevet-brevetabilite` (avis) ou `brevet-fto` (liberté d'exploitation).
