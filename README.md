# Skills — analyse de brevets et d'articles scientifiques

*[English version](README.en.md)* — les skills en anglais sont dans `en/` (`./installer.sh --en`).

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

### Prérequis
- **Claude Code** (CLI, application de bureau ou extension VS Code / JetBrains), ou un compte **claude.ai** /
  **Claude Desktop** avec les skills activés.
- **Python 3.10+** pour les scripts (bibliothèque standard uniquement, rien à installer) et une connexion Internet
  pour les sources (OpenAlex, arXiv, Crossref).
- Facultatif : `pdftotext` (paquet `poppler-utils` / `poppler`) pour extraire le texte des PDF ; `git`.

### Linux et macOS (Claude Code)
```bash
git clone https://github.com/ENNAJI/Skills.git ~/Skills
~/Skills/installer.sh                            # tous les métiers → liens dans ~/.claude/skills
~/Skills/installer.sh recherche-scientifique     # ou un seul métier
```

### Windows (Claude Code)
Dans PowerShell (jonctions de dossiers : aucun droit administrateur nécessaire) :
```powershell
git clone https://github.com/ENNAJI/Skills.git $HOME\Skills
powershell -ExecutionPolicy Bypass -File $HOME\Skills\installer.ps1                  # tous les métiers
powershell -ExecutionPolicy Bypass -File $HOME\Skills\installer.ps1 propriete-intellectuelle
```
Sans git : télécharger `Skills-tous.zip` depuis la page [Releases](https://github.com/ENNAJI/Skills/releases),
le décompresser, puis lancer `installer.ps1` (ou `installer.sh`) depuis le dossier obtenu.

### Installation manuelle (toutes plateformes)
Copier le dossier d'un skill (par exemple `recherche-scientifique/article-structure/`) dans `~/.claude/skills/`
(`%USERPROFILE%\.claude\skills\` sous Windows). Pour un seul projet : `<projet>/.claude/skills/`, à versionner avec
le projet pour le partager avec l'équipe.

### claude.ai et Claude Desktop
Télécharger le zip du skill voulu depuis les [Releases](https://github.com/ENNAJI/Skills/releases) (un zip par skill),
puis **Paramètres › Fonctionnalités › Skills › Téléverser un skill**. Les scripts sont exécutés dans l'environnement
de code de Claude : ils doivent pouvoir accéder à Internet (OpenAlex, Crossref, arXiv).

### Vérifier, mettre à jour, désinstaller
```bash
ls -l ~/.claude/skills                 # un lien par skill vers ce dépôt
git -C ~/Skills pull                   # mise à jour : les liens pointent vers le dépôt, rien à réinstaller
~/Skills/installer.sh --desinstaller   # retire les liens (Windows : installer.ps1 -Desinstaller)
```
Redémarrer Claude Code (ou ouvrir une nouvelle session) après une installation pour que les skills soient pris en compte.

## Utilisation

### Lancer un skill
- **Explicitement** : taper `/` puis le nom du skill, suivi de l'argument indiqué par l'aide :
  ```
  /brevet-lecture ~/Brevets/EP3812345A1.pdf
  /article-structure ~/Articles/manuscrit.pdf
  /article-verification-references ~/Articles/manuscrit.pdf
  ```
- **Automatiquement** : décrire la tâche en langage naturel ; Claude charge le skill dont la description correspond.
  « Vérifie les références de ce manuscrit et signale les articles rétractés » → `article-verification-references`.
  « Est-ce que ce produit risque de contrefaire le brevet EP… en France ? » → `brevet-fto`.

### Exemples de parcours
**Analyse d'un brevet**
```
/brevet-lecture brevet.pdf                       → fiche de lecture, arbre des revendications
/brevet-revendications                            → caractéristiques 1.1, 1.2… de chaque indépendante
/brevet-recherche-anteriorite                     → équations et liens Espacenet / Google Patents / Lens
/brevet-brevetabilite D1.pdf D2.pdf               → tableau comparatif, nouveauté, activité inventive, X/Y/A
/brevet-redaction                                 → revendications reformulées et replis
```
**Relecture d'un article**
```
/article-structure article.pdf                    → anomalies S1, S2… (structure, figures, citations)
/article-verification-references article.pdf      → bilan Crossref, références inventées ou rétractées
/article-methodologie                             → grille EQUATOR, anomalies M1, M2…
/article-recherche-bibliographique                → travaux proches (OpenAlex, arXiv)
/article-originalite                              → contributions, recouvrements D/P/C
/article-revue-cible                              → revues classées (IF≈, DOAJ, APC)
/article-review-simulee Q1 3 reviewers            → rapports et décision de l'éditeur
/article-reponse-reviewers                        → lettre de réponse point par point
```
Les skills se passent le relais : le résultat d'un skill (liste des caractéristiques, articles trouvés, anomalies)
sert d'entrée au suivant dans la même conversation.

### Avec ABI et AAS
`brevet-utiliser-abi` et `article-utiliser-aas` installent et pilotent les applications
[ABI](https://github.com/ENNAJI/ABI) et [AAS](https://github.com/ENNAJI/AAS), qui automatisent toute l'analyse et
produisent des rapports Markdown, DOCX et HTML. **Une analyse complète consomme le quota de l'IA choisie** (Claude,
Codex) ou des crédits d'API ; les skills préviennent avant de lancer.

### Scripts seuls (sans Claude)
```bash
cd ~/Skills
python3 recherche-scientifique/article-verification-references/scripts/verifier_references.py refs.txt
python3 recherche-scientifique/article-recherche-bibliographique/scripts/recherche_openalex.py "crack detection UAV" --depuis 2020
python3 recherche-scientifique/article-revue-cible/scripts/revues_openalex.py "morphing wing" --oa
python3 propriete-intellectuelle/brevet-recherche-anteriorite/scripts/urls_recherche.py -c "drone|UAV" -c "battery swap" --avant 2023-06-01
```
Chaque script affiche son aide avec `--help` (sous Windows : `python` au lieu de `python3`). Sorties en tableau
Markdown, ou `--json` pour les scripts bibliographiques. Option `--mailto adresse` (facultative) : accès prioritaire
OpenAlex / Crossref ; aucune adresse n'est envoyée par défaut.

### Dépannage
| Problème | Solution |
|---|---|
| Le skill n'apparaît pas dans `/` | redémarrer Claude Code ; vérifier `ls -l ~/.claude/skills` ; le champ `name` du `SKILL.md` doit être identique au nom du dossier |
| « ignoré : un dossier non lié existe déjà » | un skill du même nom est déjà installé : le renommer ou le supprimer, puis relancer l'installateur |
| Script : `échec de api.openalex.org` / erreur 429 | réseau ou limite de débit : réessayer plus tard, ajouter `--mailto` |
| PDF illisible ou texte vide | PDF scanné : `ocrmypdf entree.pdf sortie.pdf`, puis relancer |
| Windows : exécution des scripts PowerShell bloquée | lancer avec `powershell -ExecutionPolicy Bypass -File installer.ps1` |

## Ajouter un métier ou un skill

Créer `<métier>/<nom-du-skill>/SKILL.md` avec un en-tête `name` (identique au nom du dossier, unique dans tout le dépôt : préfixe par domaine) et `description` (ce que fait le skill et quand l'utiliser ; éviter « : » suivi d'un espace, ou mettre la description entre guillemets), puis relancer `installer.sh` ; `./empaqueter.sh` produit les zips de release dans `dist/`.

## Avertissement

Ces skills assistent l'analyse ; ils ne remplacent ni l'avis d'un conseil en propriété industrielle ou d'un avocat (brevetabilité, liberté d'exploitation), ni l'évaluation par les pairs.
