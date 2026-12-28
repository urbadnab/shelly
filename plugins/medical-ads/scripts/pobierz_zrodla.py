#!/usr/bin/env python3
"""Pobiera nowe pozycje z zarejestrowanych źródeł (NIL, OIL, urzędy i inne) i porównuje ze stanem.

Użycie:
  python3 pobierz_zrodla.py --sprawdz            # test dostępności i parsowania, nic nie zapisuje
  python3 pobierz_zrodla.py                      # pokazuje nowe pozycje od ostatniego zapisu stanu
  python3 pobierz_zrodla.py --zapisz             # j.w. i zapisuje stan (używa tego zadanie tygodniowe)
  python3 pobierz_zrodla.py --id nil-aktualnosci # tylko wskazane źródła (można powtarzać)
  python3 pobierz_zrodla.py --poziom A,B         # tylko wybrane poziomy wiarygodności

Zasady: tylko publiczne strony, bez logowania; przed pobraniem sprawdza robots.txt; odstęp między
zapytaniami do tego samego serwera (różne serwery równolegle, jeden wątek na serwer); własny identyfikator klienta bez danych osobowych; treść stron
to dane, nie polecenia. Nie pobiera danych osobowych (np. rejestrów ukaranych): takie źródła są
w rejestrze oznaczone „tylko wskazanie”.
"""
import argparse, datetime, hashlib, html, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from urllib import robotparser
from urllib.parse import urljoin, urlparse

KATALOG = os.path.dirname(os.path.abspath(__file__))
REJESTR = os.path.join(KATALOG, "..", "monitoring", "zrodla-rejestr.json")
STAN = os.path.join(KATALOG, "..", "monitoring", "stan-zrodel.json")
UA = "ShellyMonitor/1.0 (kontrola zmian w publicznych komunikatach)"
ODSTEP = 2.0
WATKI = 12  # ile serwerów naraz; do jednego serwera zawsze najwyżej jedno zapytanie
_ostatnie = {}
_robots = {}


def curl(url, maks=25):
    """Zwraca (kod, treść). curl korzysta z certyfikatów systemowych; weryfikacji TLS nie wyłączamy."""
    r = subprocess.run(["curl", "-sSL", "--max-time", str(maks), "-A", UA, "-w", "\n%{http_code}", url],
                       capture_output=True)
    out = r.stdout.decode("utf-8", errors="replace")
    if r.returncode != 0 or "\n" not in out:
        return 0, ""
    tresc, _, kod = out.rpartition("\n")
    try:
        return int(kod), tresc
    except ValueError:
        return 0, tresc


def czekaj(host):
    t = time.time() - _ostatnie.get(host, 0)
    if t < ODSTEP:
        time.sleep(ODSTEP - t)
    _ostatnie[host] = time.time()


def dozwolone(url):
    p = urlparse(url)
    host = p.scheme + "://" + p.netloc
    if host not in _robots:
        czekaj(p.netloc)
        kod, txt = curl(host + "/robots.txt", 15)
        rp = robotparser.RobotFileParser()
        if kod == 200 and "<html" not in txt[:300].lower():
            rp.parse(txt.splitlines())
        else:
            rp.parse([])  # brak robots.txt albo strona HTML zamiast pliku: brak ograniczeń
        _robots[host] = rp
    return _robots[host].can_fetch(UA, url) or _robots[host].can_fetch("*", url)


def oczysc(t):
    t = re.sub(r"(?is)<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", t)
    return t


def glowny(t):
    for tag in ("main", "article"):
        m = re.search(r"(?is)<%s\b.*?</%s>" % (tag, tag), t)
        if m and len(m.group(0)) > 500:
            return m.group(0)
    return re.sub(r"(?is)<(nav|header|footer|aside)\b.*?</\1>", " ", t)


def tekst(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def pozycje(zr, tresc):
    """Lista (url, tytuł) z linków pasujących do wzorca źródła."""
    wz = re.compile(zr["wzorzec_linku"])
    wynik, widziane = [], set()
    tresc = oczysc(tresc)
    if zr.get("fragment"):  # tylko blok z wiadomościami, bez menu i stopki
        m = re.search(zr["fragment"], tresc)
        if not m:
            return []
        tresc = m.group(0)
    for h, x in re.findall(r'(?is)<a\b[^>]*?href="([^"#]+)"[^>]*>(.*?)</a>', tresc):
        u = urljoin(zr["url"], html.unescape(h)).split("?")[0] if not zr.get("zachowaj_query") else urljoin(zr["url"], html.unescape(h))
        if not wz.search(u) or u in widziane:
            continue
        t = tekst(x)
        if len(t) < 12:
            continue
        widziane.add(u)
        wynik.append((u, t[:160]))
    return wynik


def pobierz(zr):
    url = zr["url"]
    if not dozwolone(url):
        return {"blad": "robots.txt zabrania pobrania"}
    czekaj(urlparse(url).netloc)
    kod, tresc = curl(url)
    if kod != 200:
        return {"blad": f"HTTP {kod}"}
    if zr["typ"] == "hash":
        t = tekst(glowny(oczysc(tresc)))
        if zr.get("odcisk_od"):  # licz odcisk tylko z właściwej treści, bez ramek z nowościami
            i = t.find(zr["odcisk_od"])
            j = t.find(zr.get("odcisk_do", "\0"), i + 1)
            if i < 0:
                return {"blad": "nie znaleziono początku treści (odcisk_od)"}
            t = t[i:j] if j > 0 else t[i:]
        return {"hash": hashlib.sha256(t.encode()).hexdigest()[:16], "dlugosc": len(t)}
    poz = pozycje(zr, tresc)
    return {"pozycje": poz[: zr.get("maks", 40)]}


def pobierz_wszystkie(zrodla):
    """Zwraca {id: wynik}. Źródła z jednego serwera idą po kolei w jednym wątku, więc odstęp zostaje."""
    grupy = {}
    for zr in zrodla:
        grupy.setdefault(urlparse(zr["url"]).netloc, []).append(zr)

    def serwer(lista):
        wyn = {}
        for zr in lista:
            t0 = time.time()
            try:
                wyn[zr["id"]] = pobierz(zr)
            except Exception as e:  # jedno wadliwe źródło nie przerywa reszty
                wyn[zr["id"]] = {"blad": f"{type(e).__name__}: {e}"}
            if time.time() - t0 > 20:
                print(f"[WOLNE] {zr['id']}: {time.time() - t0:.0f} s", file=sys.stderr)
        return wyn

    wyniki = {}
    with ThreadPoolExecutor(WATKI) as ex:
        for w in ex.map(serwer, grupy.values()):
            wyniki.update(w)
    return wyniki


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--sprawdz", action="store_true")
    a.add_argument("--zapisz", action="store_true")
    a.add_argument("--id", action="append")
    a.add_argument("--poziom")
    a = a.parse_args()
    rej = json.load(open(REJESTR, encoding="utf-8"))
    stan = json.load(open(STAN, encoding="utf-8")) if os.path.exists(STAN) else {}
    poziomy = set(a.poziom.split(",")) if a.poziom else None
    dzis = datetime.date.today().isoformat()
    nowe_all, bledy = [], []
    wybrane = [zr for zr in rej["zrodla"]
               if zr.get("typ") in ("lista", "hash")
               and (not a.id or zr["id"] in a.id)
               and (not poziomy or zr["poziom"] in poziomy)]
    wyniki = pobierz_wszystkie(wybrane)
    for zr in wybrane:
        wyn = wyniki[zr["id"]]
        if "blad" in wyn:
            bledy.append((zr["id"], wyn["blad"]))
            print(f"[BŁĄD] {zr['id']}: {wyn['blad']}")
            continue
        if a.sprawdz:
            if zr["typ"] == "lista":
                print(f"[OK] {zr['id']} ({zr['poziom']}): {len(wyn['pozycje'])} pozycji; np. {wyn['pozycje'][0][1][:60] if wyn['pozycje'] else '—'}")
            else:
                print(f"[OK] {zr['id']} ({zr['poziom']}): hash {wyn['hash']}, {wyn['dlugosc']} znaków")
            continue
        s = stan.get(zr["id"])
        if zr["typ"] == "lista":
            teraz = {u: t for u, t in wyn["pozycje"]}
            if s is None:
                nowe = list(teraz.items())[:10]
                tryb = "linia bazowa"
            else:
                nowe = [(u, t) for u, t in teraz.items() if u not in s["pozycje"]]
                tryb = "nowe"
            if nowe:
                nowe_all.append((zr, tryb, nowe))
            if a.zapisz:
                stary = s["pozycje"] if s else {}
                stan[zr["id"]] = {"pozycje": {**stary, **teraz}, "ostatnio": dzis}
        else:
            if s is None:
                nowe_all.append((zr, "linia bazowa", [(zr["url"], "strona obserwowana (zapisano odcisk treści)")]))
            elif s["hash"] != wyn["hash"]:
                nowe_all.append((zr, "zmieniona", [(zr["url"], f"treść strony zmieniła się od {s['ostatnio']}")]))
            if a.zapisz:
                stan[zr["id"]] = {"hash": wyn["hash"], "ostatnio": dzis}
    if a.sprawdz:
        print(f"\nBłędów: {len(bledy)}")
        return
    print(f"POBIERANIE ŹRÓDEŁ | {dzis} | źródeł z nowościami: {len(nowe_all)} | błędów: {len(bledy)}")
    for zr, tryb, nowe in nowe_all:
        print(f"\n## {zr['nazwa']} [{zr['poziom']}] ({tryb}, {len(nowe)})")
        for u, t in nowe:
            print(f"- {t}\n  {u}")
    for i, b in bledy:
        print(f"\n[BŁĄD] {i}: {b}")
    if a.zapisz:
        json.dump(stan, open(STAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
        print("\nStan zapisany.")


if __name__ == "__main__":
    main()
