#!/usr/bin/env python3
"""Builds prior art search queries and links (Espacenet, Google Patents, Lens), no API key needed.

Each --concept is a group of synonyms separated by "|" (OR); concepts are combined with AND.
Examples:
  python3 prior_art_urls.py -c "drone|UAV|multirotor|unmanned aerial" -c "battery swap|battery exchange" \
      -c "station|base|dock" --cpc B64U50/39 --cpc B60L53/80 --before 2023-06-01
  python3 prior_art_urls.py -c "crack|fissure" -c "bridge|viaduct" --applicant "Skydio"
"""
import argparse
import urllib.parse


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-c", "--concept", action="append", required=True, help="synonyms separated by |")
    ap.add_argument("--cpc", action="append", default=[], help="CPC class (e.g. B64U50/39), repeatable")
    ap.add_argument("--before", help="priority date of the patent under study (YYYY-MM-DD): prior art before that date")
    ap.add_argument("--applicant", help="applicant / proprietor")
    a = ap.parse_args()
    concepts = [[t for t in c.split("|") if t.strip()] for c in a.concept]

    # Espacenet (CQL syntax: ctxt = title + abstract + claims)
    cql = [f"ctxt=({' OR '.join(chr(34) + t.strip() + chr(34) for t in c)})" for c in concepts]
    if a.cpc:
        cql.append("cpc any \"" + " ".join(a.cpc) + "\"")
    if a.before:
        cql.append(f"pd<{a.before.replace('-', '')}")
    if a.applicant:
        cql.append(f'pa="{a.applicant}"')
    esp = " AND ".join(cql)

    # Google Patents: one q parameter per concept (AND between q), OR inside
    gp = [("q", "(" + " OR ".join(f'"{t.strip()}"' for t in c) + ")") for c in concepts]
    gp += [("q", f"CPC={cpc.replace('/', '%2F')}") for cpc in a.cpc]
    if a.before:
        gp.append(("before", "priority:" + a.before.replace("-", "")))
    if a.applicant:
        gp.append(("assignee", a.applicant))

    # Lens: free Boolean query
    lens = " AND ".join("(" + " OR ".join(f'"{t.strip()}"' for t in c) + ")" for c in concepts)
    if a.cpc:
        lens += " AND (" + " OR ".join(f"class_cpc.symbol:{c}" for c in a.cpc) + ")"

    print("## Query (readable)\n")
    print("  AND  ".join("(" + " OR ".join(c) + ")" for c in concepts)
          + (f"  AND  CPC ∈ {{{', '.join(a.cpc)}}}" if a.cpc else "")
          + (f"  AND  before {a.before}" if a.before else "") + "\n")
    print("## Espacenet\n")
    print(f"CQL query: `{esp}`\n")
    print("https://worldwide.espacenet.com/patent/search?q=" + urllib.parse.quote(esp) + "\n")
    print("## Google Patents\n")
    print("https://patents.google.com/?" + "&".join(f"{k}={urllib.parse.quote(v, safe='%')}" for k, v in gp) + "\n")
    print("## Lens.org\n")
    print("https://www.lens.org/lens/search/patent/list?q=" + urllib.parse.quote(lens) + "\n")
    print("*Open the links in a browser; for each document record: number, priority date, "
          "relevant passages (paragraphs, figures), category X / Y / A.*")


if __name__ == "__main__":
    main()
