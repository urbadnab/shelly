#!/usr/bin/env python3
"""ShellyMed: skaner fraz zakazanych i ryzykownych w materiałach medycznych.

Użycie:
  python3 frazy.py --typ lecz,meta plik1.txt plik2.pdf
  pdftotext -layout ulotka.pdf - | python3 frazy.py --typ supl -

Typy (--typ, można kilka po przecinku):
  lecz    podmiot wykonujący działalność leczniczą (przychodnia, klinika, gabinet w RPWDL)
  lekarz  lekarz lub lekarz dentysta jako osoba
  lek     produkt leczniczy (lek)
  supl    suplement diety lub inna żywność
  kosm    kosmetyk
  wyrob   wyrób medyczny lub usługa wykonywana wyrobem
  apteka  apteka lub punkt apteczny
  niemed  gabinet niemedyczny (kosmetologia, dietetyk, trener, terapeuta)
  meta    płatna reklama na Facebooku lub Instagramie
Wiersze z „dotyczy = all” są sprawdzane zawsze.

To pierwszy, mechaniczny przegląd. Każde trafienie trzeba ocenić w kontekście
(zaprzeczenie, cytat, nazwa własna, inny sens słowa). Skrypt tylko czyta.
"""
import argparse, csv, html, os, re, subprocess, sys

TSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reference", "medycyna", "frazy.tsv")
NEG = re.compile(r"\b(nie|nigdy nie)\s+(\w+\s+){0,1}$", re.I)


def wczytaj_tekst(sciezka):
    if sciezka == "-":
        return sys.stdin.read()
    ext = os.path.splitext(sciezka)[1].lower()
    if ext == ".pdf":
        try:
            return subprocess.run(["pdftotext", "-layout", sciezka, "-"], capture_output=True, text=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError) as e:
            sys.exit(f"Nie mogę odczytać PDF ({e}). Zainstaluj poppler albo podaj tekst przez stdin.")
    with open(sciezka, encoding="utf-8", errors="replace") as f:
        t = f.read()
    if ext in (".html", ".htm", ".tsx", ".jsx", ".svg"):
        t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", t)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return t


def main():
    p = argparse.ArgumentParser(description="Skaner fraz ShellyMed")
    p.add_argument("--typ", default="", help="typy nadawcy i przedmiotu, po przecinku")
    p.add_argument("--tsv", default=TSV)
    p.add_argument("pliki", nargs="+")
    a = p.parse_args()
    typy = {t.strip() for t in a.typ.split(",") if t.strip()}

    with open(a.tsv, encoding="utf-8") as f:
        reguly = [r for r in csv.DictReader(f, delimiter="\t")]
    aktywne = []
    for r in reguly:
        dot = {d.strip() for d in r["dotyczy"].split(",")}
        if "all" in dot or dot & typy:
            aktywne.append((re.compile(r["wzorzec"], re.I), r))

    trafienia = []
    for plik in a.pliki:
        tekst = wczytaj_tekst(plik)
        for nr, linia in enumerate(tekst.splitlines(), 1):
            if not linia.strip():
                continue
            widziane = set()
            for rx, r in aktywne:
                for m in rx.finditer(linia):
                    klucz = (r["id"], nr)
                    if klucz in widziane:
                        continue
                    widziane.add(klucz)
                    przed = linia[max(0, m.start() - 40):m.start()]
                    uwaga = "SPRAWDŹ KONTEKST: możliwe zaprzeczenie" if NEG.search(przed) else ""
                    frag = linia[max(0, m.start() - 50):m.end() + 50].strip()
                    trafienia.append((r["poziom"], plik, nr, m.group(0), frag, r, uwaga))

    kolej = {"K": 0, "W": 1, "D": 2}
    # Jedno trafienie na to samo miejsce i kategorię: zostaje najwyższy poziom (np. S03 i S03b).
    najlepsze = {}
    for t in trafienia:
        k = (t[1], t[2], t[3].lower(), t[5]["kategoria"])
        if k not in najlepsze or kolej.get(t[0], 9) < kolej.get(najlepsze[k][0], 9):
            najlepsze[k] = t
    trafienia = list(najlepsze.values())
    trafienia.sort(key=lambda x: (kolej.get(x[0], 9), x[1], x[2]))
    print(f"SKANER FRAZ SHELLYMED | typy: {','.join(sorted(typy)) or 'tylko all'} | reguł: {len(aktywne)} | trafień: {len(trafienia)}")
    for poz, plik, nr, slowo, frag, r, uwaga in trafienia:
        print(f"[{poz}] {r['id']} {os.path.basename(plik)}:{nr} „{slowo}” | {r['kategoria']} | {r['podstawa']}")
        print(f"     kontekst: …{frag}…")
        print(f"     zamiennik: {r['zamiennik']}" + (f" | {uwaga}" if uwaga else ""))
    if not trafienia:
        print("Brak trafień. To nie znaczy, że materiał jest zgodny: skaner nie widzi sensu, obrazów ani kontekstu.")


if __name__ == "__main__":
    main()
