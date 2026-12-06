# Kontrole Shelly (czytaj tylko sekcje wybrane w macierzy)

## A. Marka, ton i design system
Źródło: profil, sekcje „Ton i styl” i „Design system”.
- Zakazane słowa i konstrukcje, zwrot do odbiorcy (Ty, Pan/Pani), emoji, hashtagi, struktura i długość captionu.
- Spójność nazwy marki, adresu, telefonu, godzin w materiale i w serii.
- Kolory, fonty, logo, kolor akcentowy, układy serii, rozmiary pisma, limity tekstu na grafice.
- Nazwy plików według konwencji projektu.
- Czy tekst brzmi jak człowiek, a nie generator (tiki w sekcji B).

## B. Język (każde słowo)
- Pisownia, interpunkcja, odmiana nazwisk, wielkie litery, polskie cudzysłowy, myślniki (długi myślnik jako przerywnik w tekście ciągłym to błąd typograficzny, a w wielu profilach twarda reguła).
- Spójność tytułów i skrótów („lek.” a „dr”, „ul.”, „godz.”), liczb, jednostek, dat (format, dzień tygodnia).
- Sierotki (jednoliterowe spójniki i przyimki na końcu wiersza), twarde spacje, dzielenie wyrazów, nadmiar wykrzykników i wersalików.
- Składnia, kalki z angielskiego, powtórzenia, dwuznaczności, błędy logiczne.
- Tiki generatora: „w dzisiejszych czasach”, „warto zauważyć”, „podsumowując”, „ponadto”, „dodatkowo” jako łącznik, „kluczowy”, „kompleksowy”, „innowacyjny”, „wyjątkowy”, „holistyczny”, „unikalny”, pytanie retoryczne w haku, trzy równoległe punkty z przyzwyczajenia, sztuczne napięcie, wykrzyknik na końcu każdego akapitu.
- Czytelność dla grupy docelowej (długość zdań, żargon).
- Materiał w języku angielskim: sprawdzasz poprawność i spójność wariantu (UK albo US) tak samo dokładnie.

## C. Fakty
- Każde twierdzenie porównaj ze źródłem lokalnym z profilu, a gdy to potrzebne, z oficjalnym źródłem w sieci.
- Status: POTWIERDZONE, BŁĘDNE, NIEPOTWIERDZONE, NIEWERYFIKOWALNE (opinia).
- Treść medyczna lub specjalistyczna: oceniasz zgodność z aktualną wiedzą i wytycznymi (MZ, NFZ, WHO, towarzystwa naukowe), ale wartości kliniczne (dawki, progi) oznaczasz „do zatwierdzenia przez specjalistę”.
- Daty i dni tygodnia zawsze z kalendarza w Pythonie, nigdy z pamięci.
- Opinie, cytaty, referencje: autentyczność i zgoda autora na publikację.

## D. Prawo i zgodność (PL i UE)
Zakres zależy od branży z profilu. Domyślnie:
- **Reklama i informacja o usługach:** ustawa o przeciwdziałaniu nieuczciwym praktykom rynkowym (wprowadzanie w błąd, fałszywe opinie), ustawa o zwalczaniu nieuczciwej konkurencji (reklama porównawcza); w ochronie zdrowia art. 14 ustawy o działalności leczniczej, Kodeks Etyki Lekarskiej, uchwały NRL; zawody regulowane według ich samorządów.
- **Konsument:** ustawa o prawach konsumenta (odstąpienie, informacje przedumowne), ustawa o informowaniu o cenach (w tym najniższa cena z 30 dni przy obniżkach), promocje, vouchery (VAT bonów).
- **Dane osobowe:** RODO, Prawo komunikacji elektronicznej (marketing bezpośredni, cookies), zgody na wizerunek, dane szczególnych kategorii, formularze, komunikatory.
- **Prawo autorskie:** wizerunek (art. 81 ustawy o prawie autorskim), licencje zdjęć, grafik, muzyki, fontów, cytaty.
- **Konkursy i loterie** (regulamin, ustawa o grach hazardowych przy losowaniu), **oznaczanie współpracy** (wytyczne UOKiK dla influencerów), **zasady platform** (Meta, Google, TikTok: zdrowie, kategorie specjalne, oznaczanie AI).

Procedura:
1. Wskaż przepis (akt, artykuł, ustęp).
2. Pobierz aktualne brzmienie ze źródła (receptura w `receptury.md`) albo weź z `.shelly/zrodla.md`, jeśli wpis ma mniej niż 90 dni. Zapisz URL i datę.
3. Sprawdź ostatnią nowelizację i ewentualne projekty zmian.
4. Zastosuj do fragmentu materiału. Ryzyko: niskie, średnie, wysokie. Skutek tylko, jeśli znasz go ze źródła.
5. Podaj zgodne brzmienie.
Przepisy o AI (AI Act i harmonogram stosowania) i zasady platform dotyczące treści AI zawsze sprawdzasz na nowo.

## E. Czas i aktualność
Daty i dni tygodnia, sezonowość, wygasłe oferty, „dziś” i „w tym tygodniu” bez daty, cenniki z datą wejścia w życie, święta, godziny w dni świąteczne, rok w stopce, zdarzenia, które już minęły. Dla każdej daty: czy materiał będzie aktualny w dniu publikacji i przez cały planowany okres emisji.

## F. Technika
**Social:** post 1080×1080 lub 1080×1350, stories i rolki 1080×1920 z marginesem około 250 px u góry i u dołu, okładka Facebooka z tekstem w środkowych 60% szerokości. Kontrast co najmniej 4,5:1 (3:1 dla dużego tekstu), najmniejsze pismo czytelne na telefonie, ostrość, kompresja, ucięte teksty, nakładanie się elementów.

**Druk (preflight):** format netto i brutto, spad (domyślnie 3 mm), TrimBox i BleedBox, pole bezpieczne (min. 4 mm, lepiej 5 mm), CMYK bez spotów, czarny tekst 100% K, suma farb poniżej 300%, brak RGB, przezroczystości i overprint, fonty osadzone albo na krzywych, obrazy min. 300 ppi, najcieńsza linia, najmniejsze pismo (około 9 pt dla tekstu ciągłego), znaczniki cięcia według drukarni, kolejność stron, orientacja do druku dwustronnego.
Progi: spad poniżej 3 mm lub pole bezpieczne poniżej 3 mm to K; pole bezpieczne 3 do 4 mm i pismo poniżej 8 pt to W; pismo 8 do 9 pt to D.

**Linki i QR:** każdy adres sprawdź (czy działa, dokąd prowadzi). QR odczytaj `zbarimg`, a bez niego zgłoś brak weryfikacji.

**Dostępność:** kontrast, wielkość, tekst alternatywny dla grafik z treścią (zalecenie), znaczenie nie tylko kolorem.

## G. Pochodzenie materiałów
- Zdjęcia własne, stockowe, AI. Obrazy AI są dopuszczalne, jeśli wyglądają naturalnie: oceniasz wzrokowo dłonie, twarze, napisy, tekstury, zlane elementy. Znak wodny narzędzia, licencja komercyjna planu (brak wiedzy: do potwierdzenia). Obrazu AI nie wolno przedstawiać jako prawdziwego wnętrza, sprzętu, osoby ani efektu usługi. Podobieństwo do rozpoznawalnej osoby.
- Osoby: zgoda na wizerunek, małoletni (zgoda opiekuna), pracownicy.
- Muzyka, fonty, ikony, grafiki z internetu: licencja i dozwolone użycie (fonty Google są dozwolone komercyjnie).
- Logo i znaki towarowe osób trzecich.

## H. Skuteczność (tylko sugestie)
Jedna główna myśl, jedno CTA, hierarchia, czy pierwsza sekunda zatrzymuje kciuk. Wariant zawsze z gotowym tekstem.

---

## Moduł: strona www
Wejście to URL albo kod strony (repozytorium).
- **Treść:** każda podstrona wskazana przez użytkownika, a bez wskazania: strona główna, cennik lub oferta, kontakt, o nas, regulamin, polityka prywatności (do 8 stron). Język, fakty i marka jak w A do C.
- **Dane firmy:** nazwa, adres, NIP, KRS lub CEIDG, e-mail, telefon. Zgodność między stopką, kontaktem, regulaminem i polityką prywatności. Przy sklepie i usługach online: dane wymagane przy umowach na odległość.
- **Prawo:** regulamin świadczenia usług drogą elektroniczną, polityka prywatności z obowiązkiem informacyjnym (art. 13 RODO), cookies (baner przed ustawieniem cookies nieniezbędnych, możliwość odmowy równie łatwa jak zgoda; sprawdź w kodzie lub na renderze, które skrypty ładują się przed zgodą), formularze (klauzule, checkboxy niezaznaczone domyślnie, rozdzielenie zgody marketingowej), ceny brutto, informacja o najniższej cenie przy promocjach, dostępność cyfrowa, jeśli podmiot jej podlega.
- **Technika:** linki wewnętrzne i zewnętrzne (kody odpowiedzi), wersja mobilna (render 390×844), tytuł strony i opis meta, nagłówek H1 (jeden), atrybuty alt, favicon, `robots.txt` i `sitemap.xml`, przekierowanie na HTTPS, ciężar największych obrazów.
- Nie testujesz formularzy wysyłką ani logowania. Nie oceniasz wydajności liczbowo, jeśli nie masz narzędzia.

## Moduł: e-mail, newsletter, SMS
- **Nadawca i temat:** nazwa nadawcy, temat i preheader (długość, zgodność z treścią, brak wprowadzania w błąd).
- **Prawo:** podstawa wysyłki (zgoda na marketing bezpośredni według Prawa komunikacji elektronicznej), identyfikacja nadawcy, działający link wypisu, informacja o administratorze danych, oznaczenie treści reklamowej. SMS: identyfikacja nadawcy i sposób rezygnacji.
- **Technika:** wszystkie linki i parametry UTM, obrazy z tekstem alternatywnym, wersja tekstowa, czytelność bez obrazów, szerokość około 600 px, personalizacja z wartością domyślną (brak „Cześć {first_name}”), długość SMS (160 znaków GSM, 70 z polskimi znakami).
- Sekwencje: spójność dat, ofert i kodów rabatowych między mailami.

## Moduł: dokument prawny
Regulamin, polityka prywatności, polityka cookies, umowa, klauzula, zgoda.
- **Kompletność:** elementy wymagane dla danego typu dokumentu według przepisu (pobierz brzmienie, nie z pamięci). Regulamin usług elektronicznych, obowiązek informacyjny RODO, informacje przedumowne i prawo odstąpienia przy umowach z konsumentem.
- **Klauzule niedozwolone:** porównaj z typowymi kategoriami z Kodeksu cywilnego (art. 385 z indeksem 3) i rejestrem UOKiK; zaznacz ryzyko.
- **Zgodność z rzeczywistością:** dane firmy, nazwy usług, procesy (płatności, terminy, reklamacje) zgodne ze stroną i profilem. Pozostawione miejsca typu `[DO UZUPEŁNIENIA]` to K.
- **Spójność wewnętrzna:** definicje, numeracja, odsyłacze, daty wejścia w życie, wersje.
- Granica: przy umowach indywidualnych i sporach rekomenduj konsultację z prawnikiem.

## Moduł: wideo i rolki
- Metadane: rozdzielczość, proporcje, długość, liczba klatek, dźwięk, ścieżka napisów.
- Klatki: co 2 sekundy (do 30 klatek) i zmiany scen; czytasz tekst na ekranie jak na grafice (B, C, D), strefy bezpieczne 9:16, czas ekspozycji napisu (czy da się przeczytać).
- Napisy: wypalone albo plik napisów, zgodność ze scenariuszem, jeśli jest.
- Dźwięk: transkrypcja tylko, jeśli jest `whisper`; w przeciwnym razie mowa i licencja muzyki trafiają do „Czego nie mogłam sprawdzić” albo do ręcznego sprawdzenia.
- Pierwsze 2 sekundy jako hak (H).

## I. AI i treści syntetyczne (każdy materiał)
Baza: `prawo-ai.md` (drzewo decyzji w sekcji 6, luki w sekcji 7).
- **Pochodzenie:** czy tekst, obraz, wideo, dźwięk lub głos są wygenerowane lub zmienione przez AI; metadane C2PA i IPTC, znaki wodne, cechy wizualne (dłonie, napisy, tekstury, nienaturalne odbicia), deklaracja autora, profil.
- **Kwalifikacja (AI Act art. 50):** deepfake (realistyczny, przypomina istniejące osoby, przedmioty, miejsca, podmioty lub zdarzenia); tekst informujący o sprawach interesu publicznego; utwór artystyczny lub satyryczny; ilustracja nierealistyczna; standardowa edycja; chatbot.
- **Etykieta:** czy wymagana; czy jest; czy jest jasna, wyraźna, widoczna przy pierwszym kontakcie, dostępna (kontrast, czytelność, także w wideo i audio); czy ma właściwe brzmienie (zalecane ikony UE z kodeksu praktyk).
- **Prawda mimo etykiety:** czy obraz AI nie udaje prawdziwego zespołu, wnętrza, sprzętu, klienta, efektu, produktu (UPNPR, motyw 137 AI Act); czy opinie i rekomendacje nie są wygenerowane.
- **Prawa osób:** wizerunek i głos istniejącej osoby (zgoda obejmująca AI), podobieństwo do osób publicznych, materiały intymne (zakaz art. 5 ust. 1 lit. ba od 2.12.2026), dzieci.
- **Dane:** czy do narzędzia AI wprowadzono dane osobowe lub zdrowotne (RODO, umowa powierzenia, transfer poza EOG).
- **Licencja narzędzia:** użycie komercyjne, znak wodny, atrybucja.
- **Rynek i platformy:** Meta, TikTok, YouTube, Google; USA (FTC, Nowy Jork: syntetyczni wykonawcy w reklamie), Chiny, UK — gdy kampania tam trafia.
- **Zakazane praktyki AI:** manipulacja lub wykorzystywanie słabości (wiek, choroba, sytuacja ekonomiczna) przez personalizację AI (art. 5 ust. 1 lit. a i b).
- **Luki i możliwości:** dla każdego obowiązku sprawdź, czy istnieje legalny wyjątek lub tańsza droga do celu (sekcja 7 bazy); opisz warunki i ryzyko.

Progi: deepfake bez etykiety, obraz AI udający rzeczywistość firmy, wizerunek realnej osoby bez zgody, wygenerowane opinie → K. Brak etykiety tam, gdzie wymaga jej tylko platforma, etykieta nieczytelna lub ukryta tylko w opisie przy deepfake'u, brak dokumentacji weryfikacji tekstu w interesie publicznym → W. Brak dobrowolnej etykiety przy ilustracji AI → S.
