#!/usr/bin/env python3
"""Nowe akty prawne z API Sejmu pasujące do słów kluczowych Medical Ads.
Użycie: python3 monitor.py --od 2026-12-01 [--do 2026-12-31]. Tylko odczyt."""
import argparse, datetime, json, subprocess, urllib.parse

SLOWA = ["leczni", "lekarz", "dentyst", "pacjent", "zdrow", "medycz", "farmac", "aptek", "wyrob",
         "suplement", "żywno", "reklam", "kosmet", "sztucznej inteligencji", "danych osobowych",
         "komunikacji elektronicznej", "nieuczciw", "konsument", "pielęgniar", "fizjoterap",
         "psycholog", "diagnost", "szczepie", "profilaktyk"]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--od", required=True)
    p.add_argument("--do", default=datetime.date.today().isoformat())
    a = p.parse_args()
    offset, wyniki = 0, []
    while True:
        q = urllib.parse.urlencode({"pubDateFrom": a.od, "pubDateTo": a.do, "limit": 500, "offset": offset})
        # curl zamiast urllib: korzysta z certyfikatów systemowych
        r = subprocess.run(["curl", "-sS", "--fail", "--max-time", "60", "https://api.sejm.gov.pl/eli/acts/search?" + q],
                           capture_output=True, text=True, check=True)
        d = json.loads(r.stdout)
        items = d.get("items", [])
        wyniki += [x for x in items if any(s in x.get("title", "").lower() for s in SLOWA)]
        offset += len(items)
        if not items or offset >= d.get("totalCount", 0):
            break
    print(f"Akty {a.od} do {a.do} pasujące do słów kluczowych: {len(wyniki)} (przejrzano {offset})")
    for x in sorted(wyniki, key=lambda x: x.get("promulgation", "")):
        print(f"{x.get('promulgation')} | {x.get('ELI')} | {x.get('title')}")

if __name__ == "__main__":
    main()
