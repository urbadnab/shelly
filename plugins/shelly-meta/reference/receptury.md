# Receptury techniczne Shelly (Bash)

Każde wywołanie Bash to osobna powłoka. Na początku utwórz katalog roboczy raz (`mktemp -d`), zapisz jego absolutną ścieżkę i w kolejnych poleceniach wpisuj ją wprost (`T=<ścieżka>`). Narzędzie Read wymaga ścieżek absolutnych. Pliki pośrednie tylko tam.

## Obrazy
- Wymiary: `sips -g pixelWidth -g pixelHeight "<plik>"` (macOS) albo `python3 -c "import struct,sys;..."` / `identify` (ImageMagick), jeśli `sips` nie ma.
- Oglądaj narzędziem Read. Przybliżenia: `sips -c <wys> <szer> --cropOffset <y> <x> "<plik>" --out "$T/crop.png"` albo `magick "<plik>" -crop <szer>x<wys>+<x>+<y> "$T/crop.png"`.
- Kody QR: `zbarimg -q "<plik>"`.

## PDF
- `pdfinfo -box "<plik>"`: strony, rozmiary, TrimBox, BleedBox, wersja.
- `pdffonts "<plik>"`: fonty (brak = krzywe albo grafika).
- `pdftotext -layout "<plik>" -`: tekst (nie widzi krzywych).
- Render: `pdftoppm -r 110 -png "<plik>" "$T/p"`; małe pismo i małe formaty (A6) w `-r 300` i przycinanie.
- Tekst na krzywych: `tesseract "$T/p-1.png" - -l pol` jako pomoc, zawsze potwierdzona wzrokowo. Szukaj też pliku źródłowego (HTML, .md) obok i porównaj z renderem.

## Kolory druku
- Pokrycie: `gs -q -o - -sDEVICE=inkcov "<plik>"`.
- Płyty: `gs -q -dNOPAUSE -dBATCH -sDEVICE=tiffsep -r70 -sOutputFile="$T/s%d.tif" "<plik>"`, potem konwersja do PNG i Read.
- Operatory RGB: `gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompressPages=false -dCompatibilityLevel=1.3 -sColorConversionStrategy=LeaveColorUnchanged -sOutputFile="$T/plain.pdf" "<plik>"`, potem `grep -a -c -E "^[0-9. ]+ (rg|RG|g|G)$" "$T/plain.pdf"`.
- Przezroczystość i overprint: `grep -a -c -E "/(ca|CA|SMask|OP|op|BM) " "$T/plain.pdf"`.
- Obrazy i ich rozdzielczość: `pdfimages -list "<plik>"`.
- Suma farb: maksimum c+m+y+k z operatorów `k` w `plain.pdf`.
- Odległość treści od cięcia: `gs -q -dNOPAUSE -dBATCH -sDEVICE=bbox "<plik>"` porównaj z TrimBox.

## HTML, strony i render w przeglądarce
- Przeglądarka bez interfejsu: pierwsza istniejąca z listy:
  `for b in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" "/Applications/Chromium.app/Contents/MacOS/Chromium" "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" "$(command -v google-chrome)" "$(command -v chromium)"; do [ -x "$b" ] && echo "$b" && break; done`
- Zrzut: `"<przeglądarka>" --headless=new --disable-gpu --hide-scrollbars --window-size=<szer>,<wys> --virtual-time-budget=6000 --screenshot="$T/x.png" "<file:// albo https://>"`. Telefon: `--window-size=390,844`. Pełna strona: kilka zrzutów albo `--window-size=1440,6000`.
- Pliki z zależnościami offline (np. `support.js`, `/_blob/...`): skopiuj do `$T`, usuń brakujące skrypty, zaznacz w raporcie, czego nie załadowano.
- Surowy HTML strony: `curl -sL -A "Mozilla/5.0" "<url>" -o "$T/page.html"`; tytuł, meta, H1, alt: `grep -o -i -E "<title>[^<]*|<meta name=\"description\"[^>]*|<h1[^>]*>|<img [^>]*>" "$T/page.html"`.
- Kody odpowiedzi linków: `curl -s -o /dev/null -w "%{http_code} %{url_effective}\n" -L "<url>"`.
- Cookies przed zgodą: `curl -sI -L "<url>" | grep -i set-cookie` oraz lista skryptów zewnętrznych w HTML (`grep -o -E "src=\"https?://[^\"]+" "$T/page.html" | sort -u`).
- WebFetch zwraca streszczenie modelu pomocniczego: nie cytuj z niego dosłownie, do cytatów używaj `curl`.

## Dokumenty
- DOCX: `pandoc -t plain "<plik>"` albo `unzip -p "<plik>" word/document.xml | sed -e 's/<[^>]*>//g'`.
- E-mail (.eml): `python3 -c "import email,sys;m=email.message_from_file(open(sys.argv[1]));print(m['From'],m['Subject']);[print(p.get_content_type()) for p in m.walk()]" "<plik>"`.

## Wideo
- `ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of compact "<plik>"`.
- Klatki co 2 s: `ffmpeg -v error -i "<plik>" -vf fps=1/2 -frames:v 30 "$T/f%03d.png"`.
- Zmiany scen: `ffmpeg -v error -i "<plik>" -vf "select='gt(scene,0.35)'" -vsync vfr -frames:v 20 "$T/s%03d.png"`.
- Napisy wbudowane: `ffmpeg -v error -i "<plik>" -map 0:s:0 "$T/napisy.srt"`.
- Mowa: `whisper "<plik>" --language pl --output_dir "$T"` tylko, jeśli `whisper` jest zainstalowany.

## Daty
`python3 -c "import datetime; print(datetime.date(2026,10,24).strftime('%A'))"`

## Przepisy (aktualne brzmienie)
- Kolejność źródeł: API Sejmu (`https://api.sejm.gov.pl/eli/acts/DU/<rok>/<poz>`; tekst: `.../text.pdf`), `dziennikustaw.gov.pl`, `isap.sejm.gov.pl` (przy CAPTCHA nie obchodź zabezpieczenia), `gov.pl`, `uodo.gov.pl`, `uokik.gov.pl`, `eur-lex.europa.eu`, centra pomocy platform.
- Tekst jednolity: `curl -sL "https://api.sejm.gov.pl/eli/acts/DU/<rok>/<poz>/text.pdf" -o "$T/akt.pdf" && pdftotext -layout "$T/akt.pdf" - | grep -n -A15 "Art. <nr>"`.
- Znalezienie aktualnego tekstu jednolitego: `curl -s "https://api.sejm.gov.pl/eli/acts/DU/<rok>/<poz>/references"` (sekcja „Tekst jednolity”) albo WebSearch „tekst jednolity <nazwa ustawy> <rok>”.

## Pochodzenie AI (metadane i znaki)
- Pełne metadane: `exiftool -a -G1 "<plik>"` (jeśli jest), szukaj: `DigitalSourceType` (np. `trainedAlgorithmicMedia`, `compositeWithTrainedAlgorithmicMedia`), `Software`, `Creator Tool`, `c2pa`, `jumbf`, `Credit`, nazw narzędzi.
- Bez exiftool: `mdls "<plik>"` (macOS) oraz `strings "<plik>" | grep -i -E "c2pa|jumbf|contentcredentials|trainedAlgorithmic|midjourney|dall|firefly|stable diffusion|higgsfield|openai|gemini|imagen|runway|sora|kling|ideogram|flux" | head`.
- PDF: `pdfinfo "<plik>"` (Creator, Producer), obrazy: `pdfimages -list`, potem metadane wyciągniętych obrazów.
- Wideo: `ffprobe -v error -show_entries format_tags -of default "<plik>"`.
- Brak metadanych nie dowodzi braku AI (platformy i eksport je usuwają). Oceniaj też wzrokowo i według deklaracji.
