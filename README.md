# Skills — analyse de brevets et d'articles scientifiques

Panoplie de *skills* pour [Claude Code](https://claude.com/claude-code), en français, rangés par métier. Chaque skill est un dossier contenant un `SKILL.md` (méthode, grilles, sorties attendues) et parfois des scripts Python sans dépendance (bibliothèque standard) qui interrogent des sources **gratuites et sans clé** (OpenAlex, arXiv, Crossref, liens Espacenet / Google Patents / Lens).

## Propriété intellectuelle — `propriete-intellectuelle/`

*ingénieur brevets, conseil en PI, inventeur — compagnon d'[ABI](https://github.com/ENNAJI/ABI)*

| Skill | Rôle | Script |
|---|---|---|
| [`brevet-brevetabilite`](propriete-intellectuelle/brevet-brevetabilite/SKILL.md) | Évaluer la brevetabilité d'une invention ou la validité d'un brevet face à l'art antérieur |  |
| [`brevet-fto`](propriete-intellectuelle/brevet-fto/SKILL.md) | Analyse de liberté d'exploitation (FTO, freedom to operate) et de risque de contrefaçon |  |
| [`brevet-lecture`](propriete-intellectuelle/brevet-lecture/SKILL.md) | Lire et décortiquer un brevet ou une demande de brevet (EP, FR, WO, US…) |  |
| [`brevet-recherche-anteriorite`](propriete-intellectuelle/brevet-recherche-anteriorite/SKILL.md) | Mener une recherche d'antériorités ou de veille brevets | ✔ |
| [`brevet-redaction`](propriete-intellectuelle/brevet-redaction/SKILL.md) | Rédiger ou améliorer une demande de brevet |  |
| [`brevet-revendications`](propriete-intellectuelle/brevet-revendications/SKILL.md) | Analyser les revendications d'un brevet |  |
| [`brevet-utiliser-abi`](propriete-intellectuelle/brevet-utiliser-abi/SKILL.md) | Installer et piloter ABI (Analyse de Brevet d'Invention, github.com/ENNAJI/ABI) |  |

## Recherche scientifique — `recherche-scientifique/`

*chercheur, relecteur, éditeur, doctorant — compagnon d'[AAS](https://github.com/ENNAJI/AAS)*

| Skill | Rôle | Script |
|---|---|---|
| [`article-methodologie`](recherche-scientifique/article-methodologie/SKILL.md) | Évaluer la méthodologie, la validité et la reproductibilité d'une étude |  |
| [`article-originalite`](recherche-scientifique/article-originalite/SKILL.md) | Évaluer l'originalité et le positionnement d'un article |  |
| [`article-recherche-bibliographique`](recherche-scientifique/article-recherche-bibliographique/SKILL.md) | Mener une recherche bibliographique scientifique traçable | ✔ |
| [`article-reponse-reviewers`](recherche-scientifique/article-reponse-reviewers/SKILL.md) | Rédiger la réponse aux reviewers et la révision d'un manuscrit |  |
| [`article-review-simulee`](recherche-scientifique/article-review-simulee/SKILL.md) | Simuler la relecture par les pairs d'un manuscrit |  |
| [`article-revue-cible`](recherche-scientifique/article-revue-cible/SKILL.md) | Choisir la revue où soumettre un article | ✔ |
| [`article-structure`](recherche-scientifique/article-structure/SKILL.md) | Contrôler la structure d'un article scientifique ou d'un manuscrit |  |
| [`article-utiliser-aas`](recherche-scientifique/article-utiliser-aas/SKILL.md) | Installer et piloter AAS (Analyse d'Article Scientifique, github.com/ENNAJI/AAS) |  |
| [`article-verification-references`](recherche-scientifique/article-verification-references/SKILL.md) | Vérifier la bibliographie d'un article | ✔ |

## Enchaînement type

- **Brevet** : `brevet-lecture` → `brevet-revendications` → `brevet-recherche-anteriorite` → `brevet-brevetabilite` ou `brevet-fto` → `brevet-redaction` (améliorations). `brevet-utiliser-abi` automatise l'ensemble avec ABI.
- **Article** : `article-structure` → `article-recherche-bibliographique` → `article-originalite`, `article-methodologie`, `article-verification-references` → `article-revue-cible` → `article-review-simulee` → `article-reponse-reviewers`. `article-utiliser-aas` automatise l'ensemble avec AAS.

## Installation

```bash
git clone https://github.com/ENNAJI/Skills.git ~/Skills
~/Skills/installer.sh                            # tous les métiers → liens dans ~/.claude/skills
~/Skills/installer.sh recherche-scientifique     # un seul métier
~/Skills/installer.sh --desinstaller             # retire les liens
```

Mise à jour : `git -C ~/Skills pull` (les liens pointent vers le dépôt). Dans Claude Code, un skill se lance par son nom (`/article-structure article.pdf`) ou automatiquement quand la demande correspond à sa description.

Les scripts s'utilisent aussi seuls, par exemple :

```bash
python3 recherche-scientifique/article-verification-references/scripts/verifier_references.py refs.txt
python3 recherche-scientifique/article-recherche-bibliographique/scripts/recherche_openalex.py "crack detection UAV" --depuis 2020
python3 recherche-scientifique/article-revue-cible/scripts/revues_openalex.py "morphing wing" --oa
python3 propriete-intellectuelle/brevet-recherche-anteriorite/scripts/urls_recherche.py -c "drone|UAV" -c "battery swap" --avant 2023-06-01
```

## Ajouter un métier ou un skill

Créer `<métier>/<nom-du-skill>/SKILL.md` avec un en-tête `name` (identique au nom du dossier, unique dans tout le dépôt : préfixe par domaine) et `description` (ce que fait le skill et quand l'utiliser), puis relancer `installer.sh`.

## Avertissement

Ces skills assistent l'analyse ; ils ne remplacent ni l'avis d'un conseil en propriété industrielle ou d'un avocat (brevetabilité, liberté d'exploitation), ni l'évaluation par les pairs.
