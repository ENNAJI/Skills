#!/usr/bin/env python3
"""Vérifie une bibliographie avec Crossref (gratuit, sans clé) : DOI, titre, rétractations (Retraction Watch).

Entrée : fichier texte, une référence par ligne ou numérotée ([1] …, 1. …). « - » lit l'entrée standard.
Exemples :
  python3 verifier_references.py references.txt
  python3 verifier_references.py references.txt --json > verification.json
  pdftotext article.pdf - | sed -n '/^References/,$p' | python3 verifier_references.py -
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

UA = "Skills-verification-references/1.0 (verification bibliographique)"  # en-tete HTTP : ASCII seulement
DOI = re.compile(r"\b10\.\d{4,9}/[^\s\"<>]+", re.I)
ALERTES = {"retraction": "RÉTRACTÉE", "partial_retraction": "rétractée en partie", "withdrawal": "RETIRÉE",
           "removal": "supprimée", "expression_of_concern": "expression of concern"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def sim(titre: str, ref: str) -> float:
    t, r = norm(re.sub(r"^(retracted|withdrawn)( article)?\s*:\s*", "", titre, flags=re.I)), norm(ref)
    if t and t in r:
        return 1.0
    return SequenceMatcher(None, t, r[: len(t) + 40]).ratio() if t else 0.0


def split_refs(texte: str) -> list[str]:
    texte = re.sub(r"^\s*(r[ée]f[ée]rences|bibliograph\w+)\s*$", "", texte, flags=re.I | re.M)
    for pat in (r"(?m)^\s*\[(\d{1,3})\]\s*", r"(?m)^\s*(\d{1,3})[.)]\s+"):
        parts = re.split(pat, texte)
        if len(parts) > 4:
            return [" ".join(b.split()) for b in parts[2::2] if b.strip()]
    return [" ".join(line.split()) for line in texte.splitlines() if len(line.strip()) > 20]


def crossref(c_url: str) -> dict | None:
    for essai in range(3):
        try:
            req = urllib.request.Request(c_url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)["message"]
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code not in (429, 500, 502, 503, 504) or essai == 2:
                raise
        except (urllib.error.URLError, TimeoutError):
            if essai == 2:
                raise
        time.sleep(3 * (essai + 1))
    return None


def verifier(ref: str, mailto: str) -> dict:
    q = f"&mailto={urllib.parse.quote(mailto)}" if mailto else ""
    m = DOI.search(ref)
    doi = m.group(0).rstrip(".,;)]}").lower() if m else ""
    row = {"reference": ref[:300], "doi": doi, "statut": "", "titre_trouve": "", "doi_trouve": "", "annee": "",
           "similarite": 0.0, "alerte": ""}
    if doi:
        it = crossref(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}?{q[1:]}")
        if it is None:
            row["statut"] = "DOI introuvable"
            return row
    else:
        res = crossref("https://api.crossref.org/works?rows=1&query.bibliographic="
                       + urllib.parse.quote(ref[:400]) + q)
        items = (res or {}).get("items") or []
        if not items:
            row["statut"] = "non trouvée"
            return row
        it = items[0]
    titre = " ".join(it.get("title") or [])
    s = sim(titre, ref)
    row.update(titre_trouve=titre, doi_trouve=(it.get("DOI") or "").lower(), similarite=round(s, 2),
               annee=str(((it.get("issued") or {}).get("date-parts") or [[""]])[0][0] or ""))
    if doi:
        row["statut"] = "vérifiée" if s >= 0.6 else "DOI ne correspond pas au titre cité"
    else:
        row["statut"] = "trouvée (sans DOI dans la référence)" if s >= 0.75 else "non trouvée"
    if s >= 0.6:
        notes = []
        for u in it.get("updated-by") or []:
            if u.get("type") in ALERTES:
                an = ((u.get("updated") or {}).get("date-parts") or [[None]])[0][0]
                notes.append(f"{ALERTES[u['type']]} ({an or '?'}, notice {u.get('DOI', '?')})")
        row["alerte"] = " ; ".join(dict.fromkeys(notes))
    return row


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fichier", help="fichier de références ou « - » (entrée standard)")
    ap.add_argument("--max", type=int, default=100, help="nombre maximal de références vérifiées")
    ap.add_argument("--mailto", default="", help="adresse de contact (pool « poli » de Crossref, facultatif)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    texte = sys.stdin.read() if a.fichier == "-" else open(a.fichier, encoding="utf-8").read()
    refs = split_refs(texte)[: a.max]
    rows, erreurs = [], 0
    for i, ref in enumerate(refs, 1):
        if erreurs >= 3:
            rows.append({"n": i, "reference": ref[:300], "statut": "non vérifiée (Crossref indisponible)"})
            continue
        try:
            row = verifier(ref, a.mailto)
            erreurs = 0
        except Exception as e:
            erreurs += 1
            row = {"reference": ref[:300], "statut": f"erreur ({type(e).__name__})"}
        rows.append({"n": i, **row})
        print(f"\r{i}/{len(refs)}", end="", file=sys.stderr)
        time.sleep(0.2)
    print(file=sys.stderr)
    if a.json:
        json.dump(rows, sys.stdout, ensure_ascii=False, indent=1)
        return
    alertes = [r for r in rows if r.get("alerte")]
    if alertes:
        print("**⚠ Références rétractées ou retirées :**\n")
        for r in alertes:
            print(f"- [{r['n']}] {r['titre_trouve'][:120]} — {r['alerte']}")
        print()
    compte = {}
    for r in rows:
        compte[r["statut"]] = compte.get(r["statut"], 0) + 1
    print("**Bilan** : " + " ; ".join(f"{k} : {v}" for k, v in compte.items()) + "\n")
    print("| N° | Statut | Sim. | Titre trouvé | DOI | Alerte |\n|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['n']} | {r['statut']} | {r.get('similarite', '')} | {r.get('titre_trouve', '')[:90]} "
              f"| {r.get('doi_trouve', '')} | {r.get('alerte', '')} |")
    print("\n*Une référence non trouvée n'est pas forcément fausse (livre, rapport, actes non indexés).*")


if __name__ == "__main__":
    main()
