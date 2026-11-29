#!/usr/bin/env python3
"""Construit les équations et les liens de recherche d'antériorité (Espacenet, Google Patents, Lens), sans clé d'API.

Chaque --concept est un groupe de synonymes séparés par « | » (OU) ; les concepts sont combinés par ET.
Exemples :
  python3 urls_recherche.py -c "drone|UAV|multirotor|unmanned aerial" -c "battery swap|battery exchange" \
      -c "station|base|dock" --cpc B64U50/39 --cpc B60L53/80 --avant 2023-06-01
  python3 urls_recherche.py -c "crack|fissure" -c "bridge|viaduct" --demandeur "Skydio"
"""
import argparse
import urllib.parse


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-c", "--concept", action="append", required=True, help="synonymes séparés par |")
    ap.add_argument("--cpc", action="append", default=[], help="classe CPC (ex. B64U50/39), répétable")
    ap.add_argument("--avant", help="date de priorité du brevet étudié (AAAA-MM-JJ) : antériorités avant cette date")
    ap.add_argument("--demandeur", help="déposant / titulaire")
    a = ap.parse_args()
    concepts = [[t for t in c.split("|") if t.strip()] for c in a.concept]

    # Espacenet (syntaxe CQL : ctxt = titre + résumé + revendications)
    cql = [f"ctxt=({' OR '.join(chr(34) + t.strip() + chr(34) for t in c)})" for c in concepts]
    if a.cpc:
        cql.append("cpc any \"" + " ".join(a.cpc) + "\"")
    if a.avant:
        cql.append(f"pd<{a.avant.replace('-', '')}")
    if a.demandeur:
        cql.append(f'pa="{a.demandeur}"')
    esp = " AND ".join(cql)

    # Google Patents : un paramètre q par concept (ET entre q), OU à l'intérieur
    gp = [("q", "(" + " OR ".join(f'"{t.strip()}"' for t in c) + ")") for c in concepts]
    gp += [("q", f"CPC={cpc.replace('/', '%2F')}") for cpc in a.cpc]
    if a.avant:
        gp.append(("before", "priority:" + a.avant.replace("-", "")))
    if a.demandeur:
        gp.append(("assignee", a.demandeur))

    # Lens : requête booléenne libre
    lens = " AND ".join("(" + " OR ".join(f'"{t.strip()}"' for t in c) + ")" for c in concepts)
    if a.cpc:
        lens += " AND (" + " OR ".join(f"class_cpc.symbol:{c}" for c in a.cpc) + ")"

    print("## Équation (lisible)\n")
    print("  ET  ".join("(" + " OU ".join(c) + ")" for c in concepts)
          + (f"  ET  CPC ∈ {{{', '.join(a.cpc)}}}" if a.cpc else "")
          + (f"  ET  antérieur au {a.avant}" if a.avant else "") + "\n")
    print("## Espacenet\n")
    print(f"Requête CQL : `{esp}`\n")
    print("https://worldwide.espacenet.com/patent/search?q=" + urllib.parse.quote(esp) + "\n")
    print("## Google Patents\n")
    print("https://patents.google.com/?" + "&".join(f"{k}={urllib.parse.quote(v, safe='%')}" for k, v in gp) + "\n")
    print("## Lens.org\n")
    print("https://www.lens.org/lens/search/patent/list?q=" + urllib.parse.quote(lens) + "\n")
    print("*Ouvrir les liens dans le navigateur ; noter pour chaque document : numéro, date de priorité, "
          "passages pertinents (paragraphes, figures), catégorie X / Y / A.*")


if __name__ == "__main__":
    main()
