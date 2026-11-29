#!/usr/bin/env python3
"""Revues qui publient sur un sujet (OpenAlex, gratuit) : nombre d'articles récents sur le thème, indicateurs.

Exemples :
  python3 revues_openalex.py "crack detection bridge UAV" --depuis 2021
  python3 revues_openalex.py "morphing wing compliant structure" -n 25 --oa
Indicateurs : « IF≈ » = citations moyennes à 2 ans d'OpenAlex (proche du facteur d'impact, pas le JCR officiel),
h = indice h de la revue, DOAJ = revue en accès ouvert répertoriée, APC = frais de publication affichés.
"""
import argparse
import json
import time
import urllib.parse
import urllib.request

UA = "Skills-revues-cibles/1.0 (choix de revue)"  # en-tete HTTP : ASCII seulement


def get(url: str) -> dict:
    for essai in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                return json.load(r)
        except Exception as e:
            if essai == 2:
                raise SystemExit(f"échec OpenAlex : {e}") from None
            time.sleep(3 * (essai + 1))
    return {}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sujet")
    ap.add_argument("-n", type=int, default=15, help="nombre de revues")
    ap.add_argument("--depuis", type=int, default=2021, help="articles publiés depuis cette année")
    ap.add_argument("--oa", action="store_true", help="seulement les revues en accès ouvert (DOAJ)")
    a = ap.parse_args()
    filtres = f"from_publication_date:{a.depuis}-01-01,primary_location.source.type:journal"
    params = {"search": a.sujet, "filter": filtres, "group_by": "primary_location.source.id"}
    groupes = get("https://api.openalex.org/works?" + urllib.parse.urlencode(params)).get("group_by", [])
    ids = [g["key"].rsplit("/", 1)[-1] for g in groupes if g.get("key")][: max(a.n * 2, 20)]
    nb = {g["key"].rsplit("/", 1)[-1]: g["count"] for g in groupes}
    if not ids:
        raise SystemExit("aucune revue trouvée : élargir le sujet")
    src = get("https://api.openalex.org/sources?" + urllib.parse.urlencode(
        {"filter": "openalex:" + "|".join(ids), "per-page": 50}))["results"]
    src.sort(key=lambda s: -nb.get(s["id"].rsplit("/", 1)[-1], 0))
    if a.oa:
        src = [s for s in src if s.get("is_in_doaj")]
    print(f"**Revues publiant sur « {a.sujet} » depuis {a.depuis}** (OpenAlex)\n")
    print("| # | Revue | Éditeur | Art. sur le thème | IF≈ | h | DOAJ | APC (USD) | ISSN |")
    print("|---|---|---|---|---|---|---|---|---|")
    for i, s in enumerate(src[: a.n], 1):
        st = s.get("summary_stats") or {}
        apc = s.get("apc_usd")
        print(f"| {i} | {s['display_name']} | {(s.get('host_organization_name') or '')[:30]} "
              f"| {nb.get(s['id'].rsplit('/', 1)[-1], 0)} | {st.get('2yr_mean_citedness', 0):.2f} "
              f"| {st.get('h_index', '')} | {'oui' if s.get('is_in_doaj') else 'non'} | {apc if apc else '—'} "
              f"| {s.get('issn_l') or ''} |")
    print("\n*Vérifier ensuite le quartile (SCImago, JCR), la portée (« aims & scope ») et la liste des revues "
          "prédatrices avant de soumettre.*")


if __name__ == "__main__":
    main()
