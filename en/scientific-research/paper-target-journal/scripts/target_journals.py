#!/usr/bin/env python3
"""Journals publishing on a topic (OpenAlex, free): number of recent papers on the topic, metrics.

Examples:
  python3 target_journals.py "crack detection bridge UAV" --since 2021
  python3 target_journals.py "morphing wing compliant structure" -n 25 --oa
Metrics: "IF≈" = OpenAlex 2-year mean citedness (close to the impact factor, not the official JCR),
h = journal h-index, DOAJ = listed open access journal, APC = listed article processing charge.
"""
import argparse
import json
import time
import urllib.parse
import urllib.request

UA = "Skills-target-journals/1.0 (journal selection)"  # HTTP header: ASCII only


def get(url: str) -> dict:
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                return json.load(r)
        except Exception as e:
            if attempt == 2:
                raise SystemExit(f"OpenAlex request failed: {e}") from None
            time.sleep(3 * (attempt + 1))
    return {}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("topic")
    ap.add_argument("-n", type=int, default=15, help="number of journals")
    ap.add_argument("--since", type=int, default=2021, help="papers published since this year")
    ap.add_argument("--oa", action="store_true", help="open access journals only (DOAJ)")
    a = ap.parse_args()
    filters = f"from_publication_date:{a.since}-01-01,primary_location.source.type:journal"
    params = {"search": a.topic, "filter": filters, "group_by": "primary_location.source.id"}
    groups = get("https://api.openalex.org/works?" + urllib.parse.urlencode(params)).get("group_by", [])
    ids = [g["key"].rsplit("/", 1)[-1] for g in groups if g.get("key")][: max(a.n * 2, 20)]
    count = {g["key"].rsplit("/", 1)[-1]: g["count"] for g in groups}
    if not ids:
        raise SystemExit("no journal found: broaden the topic")
    src = get("https://api.openalex.org/sources?" + urllib.parse.urlencode(
        {"filter": "openalex:" + "|".join(ids), "per-page": 50}))["results"]
    src.sort(key=lambda s: -count.get(s["id"].rsplit("/", 1)[-1], 0))
    if a.oa:
        src = [s for s in src if s.get("is_in_doaj")]
    print(f"**Journals publishing on \"{a.topic}\" since {a.since}** (OpenAlex)\n")
    print("| # | Journal | Publisher | Papers on topic | IF≈ | h | DOAJ | APC (USD) | ISSN |")
    print("|---|---|---|---|---|---|---|---|---|")
    for i, s in enumerate(src[: a.n], 1):
        st = s.get("summary_stats") or {}
        apc = s.get("apc_usd")
        print(f"| {i} | {s['display_name']} | {(s.get('host_organization_name') or '')[:30]} "
              f"| {count.get(s['id'].rsplit('/', 1)[-1], 0)} | {st.get('2yr_mean_citedness', 0):.2f} "
              f"| {st.get('h_index', '')} | {'yes' if s.get('is_in_doaj') else 'no'} | {apc if apc else '—'} "
              f"| {s.get('issn_l') or ''} |")
    print("\n*Then check the quartile (SCImago, JCR), the scope (\"aims & scope\") and predatory journal "
          "warning signs before submitting.*")


if __name__ == "__main__":
    main()
