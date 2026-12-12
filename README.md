# Shelly

Plugin do Claude Code: niezależna kontrola jakości materiałów marketingowych przed publikacją, drukiem albo wysyłką. Korekta językowa, fact-checking, analiza prawna (Polska i UE) na aktualnych źródłach, zgodność z marką, technika (social, druk, strony www, e-maile, wideo). Raporty po polsku.

## Instalacja

Potrzebujesz Claude Code i dostępu do prywatnego repozytorium github.com/urbadnab/shelly (zaproszenie od właściciela; przyjmij je w mailu z GitHuba). Twój Claude Code musi mieć dostęp do GitHuba: najprościej `brew install gh && gh auth login && gh auth setup-git`.

```
/plugin marketplace add urbadnab/shelly
/plugin install shelly@shelly
/plugin install shelly-med@shelly     # opcjonalnie: ShellyMed dla materiałów medycznych
```

Aktualizacja: `/plugin marketplace update shelly`.

Narzędzia systemowe (macOS, Homebrew), z których Shelly korzysta przy plikach:

```
brew install poppler ghostscript ffmpeg tesseract tesseract-lang zbar pandoc
```

Bez nich Shelly działa, ale w raporcie wypisze, czego nie mogła sprawdzić. Do zrzutów stron potrzebna jest przeglądarka Chrome, Brave, Chromium albo Edge.

## Komendy

| Komenda | Co robi |
|---|---|
| `/shelly-init` | Tworzy profil marki `.shelly/profil.md` w projekcie: czyta repozytorium i dopytuje o resztę. Zrób to raz na projekt. |
| `/shelly <pliki albo URL> [typ, kanał, data]` | Kontrola. W czacie werdykt i lista poprawek, pełny raport w `.shelly/raporty/`. |
| `/shelly-fix [numery]` | Wprowadza poprawki z ostatniego raportu (domyślnie wszystkie krytyczne i ważne). |
| `/shelly-med <pliki albo URL> [typ, kanał, data]` | ShellyMed (osobny plugin `shelly-med`): kontrola materiałów medycznych. |
| `/shelly-wyjatek <numer> [decyzja]` | Zapisuje odrzuconą uwagę w profilu, żeby nie wracała. |

Przykłady:

```
/shelly grafiki/post-listopad.png caption.txt post Instagram 2026-12-01
/shelly druk/ulotka-A5.pdf ulotka druk
/shelly https://example.pl strona www
/shelly-fix 1 2 4
/shelly-wyjatek 3 zostaje, tylko ta kampania
```

## ShellyMed (materiały medyczne)

Osobny agent i osobny plugin: `/plugin install shelly-med@shelly`. Działa samodzielnie, a z pluginem Shelly zyskuje `/shelly-init`, `/shelly-fix` i `/shelly-wyjatek` (te same pliki `.shelly/` w projekcie). Komenda `/shelly-med` to kontrola dla ochrony zdrowia: przychodnie, kliniki, lekarze, dentyści, medycyna estetyczna, fizjoterapia, apteki, leki, wyroby medyczne, suplementy, kosmetyki. Oprócz zwykłej kontroli:

- klasyfikuje nadawcę i przedmiot (podmiot leczniczy, lekarz, lek Rx/OTC, wyrób, suplement, kosmetyk) i dobiera właściwe przepisy;
- skanuje tekst słownikiem 68 fraz zakazanych i ryzykownych („wyleczymy”, „gwarancja”, „na pewno”, „najlepsi”, „-30%”, „botoks”, „Czy masz cukrzycę?”…) z podstawą prawną i zamiennikiem;
- weryfikuje treść medyczną na aktualnych wytycznych i źródłach urzędowych;
- sprawdza zasady reklam Meta i Google dla zdrowia.

Baza wiedzy: `plugins/shelly-med/reference/medycyna/` (stan prawny z datą, aktualizuj przy zmianach przepisów). Słownik fraz edytujesz w `plugins/shelly-med/scripts/generuj_frazy.py` i generujesz poleceniem `python3 generuj_frazy.py`. Skaner działa też samodzielnie:

```
python3 plugins/shelly-med/scripts/frazy.py --typ lecz,meta tekst.txt
```

W profilu projektu wypełnij sekcję 12 „Medycyna”. Instrukcja bazowa Shelly jest skopiowana do `plugins/shelly-med/reference/shelly-baza.md`: po zmianach w Shelly skopiuj ją ponownie.

## Treści AI i prawo (od wersji 1.2.0)

Shelly w każdym materiale sprawdza użycie AI: AI Act (art. 50: deepfake, teksty w interesie publicznym, chatboty; art. 5: zakazane praktyki; harmonogram po Digital Omnibus 2026/1744), polską ustawę o systemach sztucznej inteligencji (KRiBSI), wprowadzanie w błąd, wizerunek i głos, RODO, prawo USA, Chin i UK oraz zasady Meta, TikTok, YouTube i Google. Analizuje przepisy przesłanka po przesłance i w sekcji „LUKI I MOŻLIWOŚCI” pokazuje legalne wyjątki i tańsze ścieżki do celu, z ryzykiem. Baza: `plugins/shelly/reference/prawo-ai.md` (stan prawny z datą).

## Co sprawdza

Posty, karuzele, grafiki, reklamy, captiony, ulotki, plakaty, vouchery, PDF-y do druku, rolki i wideo (klatki), strony www na żywo, e-maile, newslettery, SMS-y, regulaminy, polityki prywatności i umowy.

Ocena 0 do 10 w siedmiu obszarach (Fakty 25%, Prawo 25%, Język 15%, Marka 15%, Technika 10%, Czas 5%, Pochodzenie 5%) i werdykt: PUBLIKOWAĆ, POPRAWIĆ I POKAZAĆ PONOWNIE, NIE PUBLIKOWAĆ, NIE MOGĘ OCENIĆ.

## Pliki w projekcie

```
.shelly/
  profil.md     zasady marki, źródła prawdy, wyjątki (commituj razem z projektem)
  zrodla.md     pamięć sprawdzonych przepisów i faktów (Shelly nie pobiera ich ponownie przez 90 dni)
  raporty/      historia kontroli; ponowna kontrola tego samego materiału porównuje się z poprzednią
```

## Ważne

Shelly nie jest radcą prawnym. Analiza opiera się na źródłach, które podaje z datą odczytu, ale w sprawach spornych i umowach indywidualnych skonsultuj się z prawnikiem. Sama Shelly niczego nie zmienia w plikach, zmiany robi tylko `/shelly-fix` na Twoje polecenie.

## Medical Ads (agencja marketingu medycznego)

`/plugin install medical-ads@shelly` — zespół 20 agentów i komendy `/ma-*`. Opis: `plugins/medical-ads/README.md`.

## Shelly Meta

`/plugin install shelly-meta@shelly` — kontrola reklam i treści pod zasady Meta dla zdrowia, medycyny estetycznej i suplementów: prognoza odrzucenia, poprawki, lista kontrolna konta, grupy 18+ i pól DSA. Komenda `/shelly-meta`. Baza: `plugins/shelly-meta/reference/zasady-meta.md`.
