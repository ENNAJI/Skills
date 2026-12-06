#!/usr/bin/env python3
"""Free literature search (OpenAlex, arXiv): Markdown table of the papers found.

Examples:
  python3 literature_search.py "crack detection UAV deep learning" -n 15 --since 2019
  python3 literature_search.py "lightweight segmentation" --source arxiv
  python3 literature_search.py "morphing airfoil" --sort citations --json > results.json
"""
import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = "Skills-literature-search/1.0 (literature search tool)"  # HTTP header: ASCII only


def get(url: str) -> bytes:
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                return r.read()
        except Exception as e:  # 429, 5xx, connection drop: retry
            if attempt == 2:
                raise SystemExit(f"request to {url.split('/')[2]} failed: {e}") from None
            time.sleep(3 * (attempt + 1))
    return b""


def openalex(q: str, n: int, since: int | None, sort: str, mailto: str) -> list[dict]:
    params = {"search": q, "per-page": min(n, 50)}
    filters = ["type:article|review|preprint"]
    if since:
        filters.append(f"from_publication_date:{since}-01-01")
    params["filter"] = ",".join(filters)
    if sort == "citations":
        params["sort"] = "cited_by_count:desc"
    if mailto:
        params["mailto"] = mailto
    data = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(params)))
    out = []
    for w in data.get("results", []):
        loc = w.get("primary_location") or {}
        authors = [a["author"]["display_name"] for a in w.get("authorships", [])[:3]]
        out.append({
            "title": w.get("display_name") or "", "year": w.get("publication_year"),
            "authors": ", ".join(authors) + (" et al." if len(w.get("authorships", [])) > 3 else ""),
            "venue": (loc.get("source") or {}).get("display_name", ""), "citations": w.get("cited_by_count", 0),
            "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
            "open_access": (w.get("open_access") or {}).get("oa_url") or "", "source": "openalex",
            "retracted": w.get("is_retracted", False)})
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
        authors = [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)]
        out.append({"title": txt("a:title"), "year": txt("a:published")[:4],
                    "authors": ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else ""), "venue": "arXiv",
                    "citations": None, "doi": txt("arxiv:doi"), "open_access": txt("a:id"), "source": "arxiv",
                    "retracted": False})
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query")
    ap.add_argument("-n", type=int, default=15, help="number of results (max 50)")
    ap.add_argument("--source", choices=["openalex", "arxiv"], default="openalex")
    ap.add_argument("--since", type=int, help="minimum publication year (OpenAlex)")
    ap.add_argument("--sort", choices=["relevance", "citations"], default="relevance")
    ap.add_argument("--mailto", default="", help="contact address (OpenAlex polite pool, optional)")
    ap.add_argument("--json", action="store_true", help="JSON output instead of the Markdown table")
    a = ap.parse_args()
    res = openalex(a.query, a.n, a.since, a.sort, a.mailto) if a.source == "openalex" else arxiv(a.query, a.n)
    if a.json:
        json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
        return
    print(f"**{len(res)} result(s)** — {a.source} — \"{a.query}\"\n")
    print("| # | Year | Title | Authors | Venue | Cit. | DOI / link |")
    print("|---|---|---|---|---|---|---|")
    for i, r in enumerate(res, 1):
        title = r["title"].replace("|", "/")[:110] + (" **[RETRACTED]**" if r["retracted"] else "")
        link = r["doi"] or r["open_access"]
        cit = "" if r["citations"] is None else r["citations"]
        print(f"| {i} | {r['year'] or ''} | {title} | {r['authors']} | {r['venue'][:40]} | {cit} | {link} |")


if __name__ == "__main__":
    main()
