#!/usr/bin/env python3
"""Recherche bibliographique gratuite (OpenAlex, arXiv) : tableau Markdown des articles trouvés.

Exemples :
  python3 recherche_openalex.py "crack detection UAV deep learning" -n 15 --depuis 2019
  python3 recherche_openalex.py "lightweight segmentation" --source arxiv
  python3 recherche_openalex.py "morphing airfoil" --tri citations --json > resultats.json
"""
import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = "Skills-recherche-biblio/1.0 (outil de recherche bibliographique)"  # en-tete HTTP : ASCII seulement


def get(url: str) -> bytes:
    for essai in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                return r.read()
        except Exception as e:  # 429, 5xx, coupure : nouvel essai
            if essai == 2:
                raise SystemExit(f"échec de {url.split('/')[2]} : {e}") from None
            time.sleep(3 * (essai + 1))
    return b""


def openalex(q: str, n: int, depuis: int | None, tri: str, mailto: str) -> list[dict]:
    params = {"search": q, "per-page": min(n, 50)}
    filtres = ["type:article|review|preprint"]
    if depuis:
        filtres.append(f"from_publication_date:{depuis}-01-01")
    params["filter"] = ",".join(filtres)
    if tri == "citations":
        params["sort"] = "cited_by_count:desc"
    if mailto:
        params["mailto"] = mailto
    data = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(params)))
    out = []
    for w in data.get("results", []):
        loc = w.get("primary_location") or {}
        auteurs = [a["author"]["display_name"] for a in w.get("authorships", [])[:3]]
        out.append({
            "titre": w.get("display_name") or "", "annee": w.get("publication_year"),
            "auteurs": ", ".join(auteurs) + (" et al." if len(w.get("authorships", [])) > 3 else ""),
            "revue": (loc.get("source") or {}).get("display_name", ""), "citations": w.get("cited_by_count", 0),
            "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
            "acces_ouvert": (w.get("open_access") or {}).get("oa_url") or "", "source": "openalex",
            "retracte": w.get("is_retracted", False)})
    return out


def arxiv(q: str, n: int) -> list[dict]:
    terms = " AND ".join(f"all:{t}" for t in re.findall(r"[\w-]+", q)[:8])
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": terms, "max_results": min(n, 50), "sortBy": "relevance"})
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    out = []
    for e in ET.fromstring(get(url)).findall("a:entry", ns):
        def txt(tag, e=e):
            return " ".join((e.findtext(tag, "", ns) or "").split())
        auteurs = [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)]
        out.append({"titre": txt("a:title"), "annee": txt("a:published")[:4],
                    "auteurs": ", ".join(auteurs[:3]) + (" et al." if len(auteurs) > 3 else ""), "revue": "arXiv",
                    "citations": None, "doi": txt("arxiv:doi"), "acces_ouvert": txt("a:id"), "source": "arxiv",
                    "retracte": False})
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("requete")
    ap.add_argument("-n", type=int, default=15, help="nombre de résultats (max 50)")
    ap.add_argument("--source", choices=["openalex", "arxiv"], default="openalex")
    ap.add_argument("--depuis", type=int, help="année de publication minimale (OpenAlex)")
    ap.add_argument("--tri", choices=["pertinence", "citations"], default="pertinence")
    ap.add_argument("--mailto", default="", help="adresse de contact (accès prioritaire OpenAlex, facultatif)")
    ap.add_argument("--json", action="store_true", help="sortie JSON au lieu du tableau Markdown")
    a = ap.parse_args()
    res = openalex(a.requete, a.n, a.depuis, a.tri, a.mailto) if a.source == "openalex" else arxiv(a.requete, a.n)
    if a.json:
        json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
        return
    print(f"**{len(res)} résultat(s)** — {a.source} — « {a.requete} »\n")
    print("| # | Année | Titre | Auteurs | Revue | Cit. | DOI / lien |")
    print("|---|---|---|---|---|---|---|")
    for i, r in enumerate(res, 1):
        titre = r["titre"].replace("|", "/")[:110] + (" **[RÉTRACTÉ]**" if r["retracte"] else "")
        lien = r["doi"] or r["acces_ouvert"]
        cit = "" if r["citations"] is None else r["citations"]
        print(f"| {i} | {r['annee'] or ''} | {titre} | {r['auteurs']} | {r['revue'][:40]} | {cit} | {lien} |")


if __name__ == "__main__":
    main()
