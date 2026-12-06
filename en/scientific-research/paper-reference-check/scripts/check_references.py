#!/usr/bin/env python3
"""Checks a bibliography with Crossref (free, no key): DOI, title, retractions (Retraction Watch).

Input: text file, one reference per line or numbered ([1] …, 1. …). "-" reads standard input.
Examples:
  python3 check_references.py references.txt
  python3 check_references.py references.txt --json > check.json
  pdftotext paper.pdf - | sed -n '/^References/,$p' | python3 check_references.py -
"""
import argparse
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from difflib import SequenceMatcher

UA = "Skills-reference-check/1.0 (bibliography check)"  # HTTP header: ASCII only
DOI = re.compile(r"\b10\.\d{4,9}/[^\s\"<>]+", re.I)
ALERTS = {"retraction": "RETRACTED", "partial_retraction": "partially retracted", "withdrawal": "WITHDRAWN",
          "removal": "removed", "expression_of_concern": "expression of concern"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def sim(title: str, ref: str) -> float:
    t, r = norm(re.sub(r"^(retracted|withdrawn)( article)?\s*:\s*", "", title, flags=re.I)), norm(ref)
    if t and t in r:
        return 1.0
    return SequenceMatcher(None, t, r[: len(t) + 40]).ratio() if t else 0.0


def split_refs(text: str) -> list[str]:
    text = re.sub(r"^\s*(r[ée]f[ée]rences|bibliograph\w+|literature cited)\s*$", "", text, flags=re.I | re.M)
    for pat in (r"(?m)^\s*\[(\d{1,3})\]\s*", r"(?m)^\s*(\d{1,3})[.)]\s+"):
        parts = re.split(pat, text)
        if len(parts) > 4:
            return [" ".join(b.split()) for b in parts[2::2] if b.strip()]
    return [" ".join(line.split()) for line in text.splitlines() if len(line.strip()) > 20]


def crossref(c_url: str) -> dict | None:
    for attempt in range(3):
        try:
            req = urllib.request.Request(c_url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)["message"]
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise
        time.sleep(3 * (attempt + 1))
    return None


def check(ref: str, mailto: str) -> dict:
    q = f"&mailto={urllib.parse.quote(mailto)}" if mailto else ""
    m = DOI.search(ref)
    doi = m.group(0).rstrip(".,;)]}").lower() if m else ""
    row = {"reference": ref[:300], "doi": doi, "status": "", "found_title": "", "found_doi": "", "year": "",
           "similarity": 0.0, "alert": ""}
    if doi:
        it = crossref(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}?{q[1:]}")
        if it is None:
            row["status"] = "DOI not found"
            return row
    else:
        res = crossref("https://api.crossref.org/works?rows=1&query.bibliographic="
                       + urllib.parse.quote(ref[:400]) + q)
        items = (res or {}).get("items") or []
        if not items:
            row["status"] = "not found"
            return row
        it = items[0]
    title = " ".join(it.get("title") or [])
    s = sim(title, ref)
    row.update(found_title=title, found_doi=(it.get("DOI") or "").lower(), similarity=round(s, 2),
               year=str(((it.get("issued") or {}).get("date-parts") or [[""]])[0][0] or ""))
    if doi:
        row["status"] = "verified" if s >= 0.6 else "DOI does not match the cited title"
    else:
        row["status"] = "found (no DOI in the reference)" if s >= 0.75 else "not found"
    if s >= 0.6:
        notes = []
        for u in it.get("updated-by") or []:
            if u.get("type") in ALERTS:
                yr = ((u.get("updated") or {}).get("date-parts") or [[None]])[0][0]
                notes.append(f"{ALERTS[u['type']]} ({yr or '?'}, notice {u.get('DOI', '?')})")
        row["alert"] = "; ".join(dict.fromkeys(notes))
    return row


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="reference file or \"-\" (standard input)")
    ap.add_argument("--max", type=int, default=100, help="maximum number of references checked")
    ap.add_argument("--mailto", default="", help="contact address (Crossref polite pool, optional)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    refs = split_refs(text)[: a.max]
    rows, errors = [], 0
    for i, ref in enumerate(refs, 1):
        if errors >= 3:
            rows.append({"n": i, "reference": ref[:300], "status": "not checked (Crossref unavailable)"})
            continue
        try:
            row = check(ref, a.mailto)
            errors = 0
        except Exception as e:
            errors += 1
            row = {"reference": ref[:300], "status": f"error ({type(e).__name__})"}
        rows.append({"n": i, **row})
        print(f"\r{i}/{len(refs)}", end="", file=sys.stderr)
        time.sleep(0.2)
    print(file=sys.stderr)
    if a.json:
        json.dump(rows, sys.stdout, ensure_ascii=False, indent=1)
        return
    alerts = [r for r in rows if r.get("alert")]
    if alerts:
        print("**⚠ Retracted or withdrawn references:**\n")
        for r in alerts:
            print(f"- [{r['n']}] {r['found_title'][:120]} — {r['alert']}")
        print()
    tally = {}
    for r in rows:
        tally[r["status"]] = tally.get(r["status"], 0) + 1
    print("**Summary**: " + "; ".join(f"{k}: {v}" for k, v in tally.items()) + "\n")
    print("| No. | Status | Sim. | Title found | DOI | Alert |\n|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['n']} | {r['status']} | {r.get('similarity', '')} | {r.get('found_title', '')[:90]} "
              f"| {r.get('found_doi', '')} | {r.get('alert', '')} |")
    print("\n*A reference that is not found is not necessarily fake (book, report, unindexed proceedings).*")


if __name__ == "__main__":
    main()
