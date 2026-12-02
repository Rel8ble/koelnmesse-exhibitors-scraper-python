"""Koelnmesse exhibitor lists (Anuga, interzum, IDS, ISM, ORGATEC...) to CSV.

Usage:
    python example.py anuga --countries DE IT --limit 0
    python example.py interzum --keywords hinges "drawer slides"
    python example.py --from-json sample.json        # offline, no token needed

Set APIFY_TOKEN in your environment (or edit TOKEN below) for live runs.
"""
import argparse
import csv
import json
import os
from collections import Counter

TOKEN = os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>")
ACTOR = "rel8ble/koelnmesse-exhibitors-scraper"


def fetch(fairs, countries, keywords, halls, website_only, limit):
    from apify_client import ApifyClient

    client = ApifyClient(TOKEN)
    run_input = {"fairs": fairs, "maxResultsPerFair": limit, "withWebsiteOnly": website_only}
    if countries:
        run_input["countries"] = countries
    if keywords:
        run_input["keywords"] = keywords
    if halls:
        run_input["halls"] = halls
    run = client.actor(ACTOR).call(run_input=run_input)
    return list(client.dataset(run["defaultDatasetId"]).iterate_items())


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fairs", nargs="*", default=["anuga"], help="anuga, interzum, ids, ism, orgatec ... or 'all'")
    p.add_argument("--countries", nargs="*", default=[], help="DE, IT, Germany, Italy ...")
    p.add_argument("--keywords", nargs="*", default=[], help="directory full-text search words")
    p.add_argument("--halls", nargs="*", default=[], help="e.g. 3.2 10")
    p.add_argument("--website-only", action="store_true")
    p.add_argument("--limit", type=int, default=100, help="max exhibitors per fair, 0 = all")
    p.add_argument("--from-json", help="read rows from a saved dataset instead of running the actor")
    p.add_argument("--out", default="exhibitors.csv")
    a = p.parse_args()

    if a.from_json:
        with open(a.from_json, encoding="utf-8") as f:
            rows = json.load(f)
    else:
        rows = fetch(a.fairs, a.countries, a.keywords, a.halls, a.website_only, a.limit)

    cols = ["companyName", "country", "city", "website", "fair", "edition", "hallStand",
            "brands", "productGroups", "profileUrl"]
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for e in rows:
            w.writerow(["; ".join(e.get(k) or []) if k in ("brands", "productGroups") else (e.get(k) or "") for k in cols])

    with_site = sum(1 for e in rows if e.get("website"))
    print(f"{len(rows)} exhibitors, {with_site} with a website -> {a.out}")
    print("Top countries:")
    for country, n in Counter(e.get("country") or "?" for e in rows).most_common(5):
        print(f"  {n:4}  {country}")
    halls = Counter(e.get("hall") or "?" for e in rows)
    print("Busiest halls:", ", ".join(f"{h} ({n})" for h, n in halls.most_common(3)))
    groups = Counter(g for e in rows for g in (e.get("productGroups") or []))
    if groups:
        print("Top product groups:", ", ".join(f"{g} ({n})" for g, n in groups.most_common(5)))
    private_label = [e["companyName"] for e in rows
                     if "private label" in ((e.get("catalogue") or {}).get("Trend subjects") or [])]
    if private_label:
        print(f"{len(private_label)} offer private label:", ", ".join(private_label[:5]))


if __name__ == "__main__":
    main()
