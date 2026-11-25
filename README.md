# Shelly

Plugin do Claude Code: niezależna kontrola jakości materiałów marketingowych przed publikacją, drukiem albo wysyłką. Korekta językowa, fact-checking, analiza prawna (Polska i UE) na aktualnych źródłach, zgodność z marką, technika (social, druk, strony www, e-maile, wideo). Raporty po polsku.

## Instalacja

Potrzebujesz Claude Code i dostępu do prywatnego repozytorium github.com/urbadnab/shelly (zaproszenie od właściciela; przyjmij je w mailu z GitHuba). Twój Claude Code musi mieć dostęp do GitHuba: najprościej `brew install gh && gh auth login && gh auth setup-git`.

```
/plugin marketplace add urbadnab/shelly
/plugin install shelly@shelly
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
| `/shelly-wyjatek <numer> [decyzja]` | Zapisuje odrzuconą uwagę w profilu, żeby nie wracała. |

Przykłady:

```
/shelly grafiki/post-listopad.png caption.txt post Instagram 2026-12-01
/shelly druk/ulotka-A5.pdf ulotka druk
/shelly https://example.pl strona www
/shelly-fix 1 2 4
/shelly-wyjatek 3 zostaje, tylko ta kampania
```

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
