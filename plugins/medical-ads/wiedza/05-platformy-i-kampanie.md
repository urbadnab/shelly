# Platformy i kampanie: zasady reklam i profili medycznych (PL)

Stan na: 2026-12-28

Statusy: [PIERWOTNE] = odczytane w oficjalnym źródle platformy; [WTÓRNE] = opracowanie albo streszczenie z wyszukiwarki (także gdy dotyczy strony oficjalnej, której treści nie dało się otworzyć); [DO POTWIERDZENIA] = wniosek własny lub brak źródła. Numery w nawiasach, np. (Z1), odsyłają do listy źródeł.

Zasada nadrzędna: zgoda platformy nie oznacza zgodności z prawem polskim (reklama działalności leczniczej, KEL, leki, wyroby medyczne, RODO). Materiał musi przejść oba filtry. Obowiązuje ostrzejsza reguła.

**Ważne ograniczenie:** stron Meta Transparency Center i Meta Business Help nie udało się odczytać (zwracają sam tytuł). Wszystkie reguły Mety poniżej są [WTÓRNE] i przed użyciem w sprawie spornej trzeba je otworzyć w przeglądarce. Zmiana 2026-12-21: zapis częściowo nieaktualny, część reguł potwierdzają kopie archiwalne (zob. dopiski 14.12 i 21.12); Pixel i CAPI nadal [WTÓRNE].

## Najważniejsze w 10 punktach

1. Google: w reklamach i na landing page'ach kierowanych na PL nie wolno używać nazw leków na receptę (na liście m.in. botox, botulinum toxin, semaglutide, ozempic, wegovy, tirzepatide, mounjaro, isotretinoin). Dotyczy też słów kluczowych. [PIERWOTNE] (G2, G3)
2. Google: promocja PRP, komórek macierzystych, terapii komórkowych i genowych jest niedozwolona poza wąskim wyjątkiem w USA. [PIERWOTNE] (G4)
3. Google: zdrowie to wrażliwa kategoria. Nie działają remarketing, Customer Match, lookalike ani rozszerzanie z własnych list; dotyczy m.in. zastrzyków i chirurgii estetycznej. [PIERWOTNE] (G5, G6)
4. Google: konwersji z kategorii zdrowia nie wolno przesyłać jako enhanced conversions ani uploadów; GA4 blokuje dane od użytkowników w usługach z branży „Health". [PIERWOTNE] (G7) i [WTÓRNE] (G8)
5. Meta: od 2025 r. ogranicza dane ze stron zdrowotnych (poziomy: obcięte parametry i URL, blokada optymalizacji na Lead/Purchase, blokada pełna). Dla przychodni trzeba sprawdzić Events Manager przed planowaniem kampanii. [WTÓRNE] (M5, M6)
6. Meta: od 2.09.2025 blokuje grupy niestandardowe, lookalike i konwersje niestandardowe, których nazwa lub reguła sugeruje stan zdrowia. [WTÓRNE] (M4)
7. Meta: reklama nie może sugerować cechy odbiorcy („Masz cukrzycę?"). Wolno pisać o usłudze („Leczenie cukrzycy"). [WTÓRNE] (M1)
8. Meta: zabiegi estetyczne, dieta i odchudzanie tylko 18+. Według źródeł wtórnych rewizja z 22.07.2026 dopuściła kosmetyczne „przed i po" dla 18+; w PL nie wolno traktować tego jako zgody prawnej. [WTÓRNE] (M2, M3)
9. TikTok: Polski nie ma na liście rynków w polityce Healthcare (stan strony: wrzesień 2026), a botoks jest niedozwolony nawet tam, gdzie zabiegi estetyczne są dopuszczalne. Domyślnie: nie planować płatnych reklam medycznych na TikToku w PL bez pisemnego potwierdzenia opiekuna. [PIERWOTNE] co do braku na liście (T1), wniosek [DO POTWIERDZENIA]
10. Opinie (Google, ZnanyLekarz): zero zachęt, zero wybiórczego zbierania, zero opinii personelu i rodziny; w odpowiedzi nie ujawniać niczego o wizycie. [PIERWOTNE] (G10, G11, Z1) oraz tajemnica lekarska [DO POTWIERDZENIA w pliku prawnym]

## Szczegóły

### 1. Meta: treść i targetowanie reklam

- Personal attributes: zakaz bezpośredniego i pośredniego twierdzenia lub sugerowania, że odbiorca ma cechę, w tym chorobę fizyczną lub psychiczną. Przykłady dozwolone: „Depression counselling", „New diabetes treatment available"; zakazane: „Do you have diabetes?", „Depression getting you down? Get help now.". Samo „ty/twój" bez cechy jest dopuszczalne. [WTÓRNE] (M1)
- Wiek: reklamy produktów i usług dietetycznych, zdrowotnych, odchudzających oraz kosmetycznych produktów, zabiegów i operacji: minimum 18 lat. [WTÓRNE] (M2, M3). Wyjątki wg opracowania: m.in. ogólny wellbeing, wybielanie zębów. [WTÓRNE] (M3)
- Zakazane: komunikaty o niższości wyglądu, wywoływanie negatywnego obrazu siebie, zbliżenia na ściskany tłuszcz. [WTÓRNE] (M2, M3)
- „Przed i po": strona Health and Wellness nosi datę 22.07.2026; źródła są sprzeczne co do wyniku. Większość mówi o dopuszczeniu zabiegów kosmetycznych dla 18+ (odchudzanie: z podanym czasem uzyskania efektu), część o dalszym zakazie dla odchudzania i przeciwzmarszczkowych. Osobna polityka o zaburzeniach odżywiania zakazuje zestawień przed/po wagi niezwiązanych z produktem lub usługą. [WTÓRNE] (M2, M3)
- Prośba o informacje zdrowotne w reklamie (np. formularz błyskawiczny) wymaga uprzedniej zgody Mety. [WTÓRNE] (M4) Zmiana 2026-12-28: potwierdzone [PIERWOTNE, kopia archiwalna], zob. dopisek.
- Targetowanie szczegółowe: od 19.01.2022 usunięto opcje związane ze zdrowiem (np. świadomość raka płuca, chemioterapia). Wiek, płeć i lokalizacja pozostały. [WTÓRNE] (M7)
- UE od 2026 r.: użytkownik może wybrać mniej spersonalizowane reklamy, więc część zasięgu dobierana jest kontekstowo. [WTÓRNE] (M8)

### 2. Meta: dane, Pixel i CAPI

- Warunki komercyjne zabraniają przesyłania Mecie informacji zdrowotnych przez jej produkty (poza przypadkami dopuszczonymi w warunkach danego produktu). [WTÓRNE] (M4)
- Filtr sygnałów ma zatrzymywać dane z Business Tools uznane za potencjalnie zdrowotne (choroby, zdrowie psychiczne, leki, procedury). [WTÓRNE] (M4)
- Ograniczenia działają na poziomie źródła danych (domena, aplikacja) i obejmują Pixel i CAPI. CAPI nie omija ograniczeń. [WTÓRNE] (M5)
- Poziomy opisywane przez agencje (nazwy i granice nie są oficjalne): (1) Core Setup: usuwane parametry własne i części URL; (2) pośredni: brak optymalizacji na Purchase i Lead, działają PageView i ViewContent; (3) pełny: praktycznie brak śledzenia i optymalizacji konwersji. Agencje zapowiadają dalsze objęcie Schedule i CompleteRegistration. [WTÓRNE] (M6), prognoza [DO POTWIERDZENIA]
- Zmiana nazwy zdarzenia na neutralną nie jest rozwiązaniem. Odwołanie od kategoryzacji: w Events Manager; według jednego dostawcy rzadko skuteczne dla faktycznie medycznych firm. [WTÓRNE] (M5)
- Nie znaleziono źródła o odrębnym traktowaniu UE. [DO POTWIERDZENIA]

### 3. Meta: etykiety AI i treści organiczne

- Etykieta „AI info" w zwykłych reklamach nadawana automatycznie przy użyciu narzędzi generatywnych Mety lub wykryciu narzędzi zewnętrznych; obowiązkowa samodeklaracja dotyczy reklam społecznych, wyborczych i politycznych. [WTÓRNE] (M9) Zmiana 2026-12-28: reklam społecznych, wyborczych i politycznych Meta w UE nie emituje, zob. dopisek.
- Niezależnie od platformy: art. 50 AI Act stosuje się od 2.08.2026; deepfake trzeba wyraźnie oznaczyć. [WTÓRNE] (streszczenie stron KE, E1)
- Instagram: treści promujące lub pokazujące zabiegi kosmetyczne należą do wrażliwych (ograniczane w rekomendacjach, zwłaszcza dla nastolatków). Standardy Społeczności obejmują też organiczną promocję zabiegów. [WTÓRNE] (M10)

### 4. Google Ads: Healthcare and medicines

- Polska ma w tabeli lokalizacji tylko apteki internetowe: „Not allowed". [PIERWOTNE] (G1)
- Reguła strony o certyfikacji: jeśli lokalizacji nie ma na liście dla danej kategorii, promocja jest tam niedozwolona. Wniosek: reklama telemedycyny związanej z przepisywaniem lub wydawaniem leków Rx (np. „e-recepta online") w PL nie jest dostępna do certyfikacji. [PIERWOTNE] reguła (G4), zastosowanie do PL [DO POTWIERDZENIA]
- Zwykła przychodnia, gabinet lekarski lub dentystyczny reklamujący wizyty: polityka nie wskazuje wymogu certyfikacji; wymagana może być weryfikacja reklamodawcy. [WTÓRNE] (G12) + brak takiego wymogu w (G1)
- Nazwy leków Rx: poza USA, Kanadą i Nową Zelandią zakazane w reklamach i na stronach docelowych; dozwolone użycie niepromocyjne (ostrzeżenia, informacje prawne, zdrowie publiczne, publikacje naukowe). [PIERWOTNE] (G2)
- Niedozwolone też: substancje niezatwierdzone, hCG do odchudzania, produkty sugerujące działanie jak lek na receptę. [PIERWOTNE] (G1)
- Rekrutacja do badań klinicznych, leczenie uzależnień, antykoncepcja i płodność: osobne ograniczenia zależne od kraju; przed kampanią sprawdzić tabelę. [PIERWOTNE] (G1)
- Spekulacyjne i eksperymentalne terapie: przed zawieszeniem konta ostrzeżenie co najmniej 7 dni. Niedozwolone apteki: zawieszenie natychmiastowe. [PIERWOTNE] (G1, G4)

### 5. Google: reklamy spersonalizowane a zdrowie

- Kategoria Health: choroby fizyczne i psychiczne, zdrowie seksualne i intymne, produkty i usługi dla chorób przewlekłych, inwazyjne procedury (w tym chirurgia kosmetyczna i zastrzyki), niepełnosprawności. [PIERWOTNE] (G6)
- Zakazane: odbiorcy tworzeni przez reklamodawcę (Customer Match, segmenty z własnych danych, lookalike, rozszerzanie odbiorców). Dozwolone: segmenty predefiniowane Google (in-market, affinity, wydarzenia życiowe), demografia, lokalizacja. Custom segments przy wrażliwej treści: tylko Display, w innych typach reklama nie będzie się wyświetlać. [PIERWOTNE] (G5, G6)
- Demand Gen domyślnie używa list reklamodawcy i może zostać ograniczony. [PIERWOTNE] (G5)
- Czy stomatologia zachowawcza lub badania profilaktyczne wpadają w kategorię: decyduje przegląd Google. Przyjąć ostrożnie, że implanty i chirurgia tak. [DO POTWIERDZENIA]

### 6. Google Business Profile

- Lekarz i dentysta mogą mieć własny profil praktyka. Przy wielu praktykach w lokalizacji: osobny profil placówki, a w nazwie profilu lekarza tylko jego dane (bez nazwy placówki). Jeden praktyk nie tworzy wielu profili na specjalizacje. Jedyny praktyk marki: jeden profil „Marka: Imię Nazwisko". [PIERWOTNE] (G9)
- Kategorie: jedna główna, możliwie precyzyjna, nieliczne dodatkowe; nie dodawać kategorii na każdy zabieg; własnych kategorii nie można tworzyć; zmiana może wymusić ponowną weryfikację. [PIERWOTNE] (G13)
- Opinie: zakaz zachęt (płatność, rabat, gratis), zniechęcania do negatywnych, proszenia tylko zadowolonych, nacisku na wystawienie opinii na miejscu, narzucania treści, limitów opinii dla personelu, próśb o wymienienie pracownika, opinii od osób w konflikcie interesów. Wolno prosić o szczerą opinię, np. linkiem lub kodem QR. [PIERWOTNE] (G10, G11)
- Odpowiedzi: bez ujawniania danych autora, bez ataków i ofert promocyjnych. [PIERWOTNE] (G11)
- Zgłaszanie opinii: tylko za naruszenie zasad; po odmowie jedno odwołanie w Reviews Management Tool. [PIERWOTNE] (G14)
- Posty: typy Aktualność, Oferta, Wydarzenie; numer telefonu w treści może skutkować odrzuceniem (użyć przycisku „Zadzwoń"). [PIERWOTNE] (G15, G16)
- Treści użytkowników i profilu: zasady ograniczonych treści obejmują m.in. wyroby zdrowotne i leki regulowane: bez ofert, cen, kuponów i linków sprzedażowych. Dla postów przychodni przyjąć: bez cen i promocji leków i wyrobów. [PIERWOTNE] (G10), zastosowanie do usług [DO POTWIERDZENIA]
- Zawieszenie profilu: narzędzie odwołań, dowody (rejestracja, zezwolenie, rachunki z tą samą nazwą i adresem), odwołanie tylko raz; nie zakładać nowego profilu. [PIERWOTNE] (G17)

### 7. TikTok

- Strona Healthcare and Pharmaceuticals (aktualizacja: wrzesień 2026) ma wymagania per rynek; Polska nie występuje. [PIERWOTNE] (T1)
- Dla grupy CZ, FI, DE, HU, IE, IT, NL, NO, PT, ES, SE, CH, UK (dla porównania, NIE dla PL): Rx zakazane; instytucje medyczne 18+ z dowodem uprawnień; zabiegi estetyczne tylko przez opiekuna TikToka, 18+; botoks zakazany; chirurgia planowa, rekonstrukcyjna i bariatryczna zakazane. [PIERWOTNE] (T1)
- Według tabeli wejścia branż dla Europy kliniki kosmetyczne w PL są zakazane. [WTÓRNE] (T2)
- Poluzowanie dla chirurgii estetycznej z marca 2026 dotyczy tylko USA i Kanady. [WTÓRNE] (T3)
- Treści organiczne i współprace płatne mają osobne zasady; nie zbadano ich aktualnej wersji. [DO POTWIERDZENIA]

### 8. YouTube

- Realistyczne treści wygenerowane lub istotnie zmienione przez AI trzeba ujawnić; przy tematach zdrowotnych etykieta jest bardziej widoczna. [WTÓRNE] (Y1)
- Funkcje YouTube Health (oznaczenie źródła, półki zdrowotne): dla licencjonowanych profesjonalistów i organizacji z nadzorem takiej osoby; dostępność w PL nieustalona. [WTÓRNE] (Y2)
- Płatne reklamy na YouTube podlegają politykom Google Ads (punkty 4 i 5). [DO POTWIERDZENIA co do wyjątków formatowych]

### 9. ZnanyLekarz

- Opinie moderowane przed publikacją; przy wątpliwościach prośba o potwierdzenie wizyty. [PIERWOTNE] (Z1)
- Zakazane: kupowanie opinii, opinie rodziny, znajomych, współpracowników, pisanie o sobie. Zgłoszenia: nierzetelne.opinie@znanylekarz.pl. [PIERWOTNE] (Z1)
- Odrzucane: treści oskarżające, dyskryminujące, wulgarne, o życiu prywatnym, z linkami i kontaktami, niebędące opisem doświadczenia. [PIERWOTNE] (Z1)
- Lekarz nie usuwa opinii sam; może odpowiedzieć lub zgłosić. [WTÓRNE] (Z2)
- Usunięcie profilu na żądanie lekarza: sprawa sporna, orzecznictwo i stanowisko UODO wymagają weryfikacji. [DO POTWIERDZENIA] (Z3)

### 10. LinkedIn

- Zasady (rewizja 18.11.2025): zakaz targetowania po danych wrażliwych, w tym zdrowotnych; zakaz nierealistycznych twierdzeń zdrowotnych i o odchudzaniu; wyroby i procedury medyczne dozwolone tylko zgodnie z prawem i 18+; Rx tylko USA/Kanada, OTC za zgodą, apteki i telezdrowie tylko USA; LinkedIn może ograniczyć każdą reklamę zdrowotną. [PIERWOTNE] (L1)
- Insight Tag nie powinien działać na stronach zbierających dane medyczne. [WTÓRNE] (L2)
- Dla przychodni LinkedIn to głównie rekrutacja personelu i B2B (medycyna pracy). [DO POTWIERDZENIA, rekomendacja]

### 11. Pomiar zgodny z zasadami

Rekomendacja (wniosek z reguł wyżej i RODO; prawnie [DO POTWIERDZENIA]):

1. Żadnych tagów reklamowych w rejestracji, portalu pacjenta, formularzach z objawami, na stronach wyników i płatności za konkretne świadczenie.
2. Na stronach marketingowych tagi dopiero po zgodzie (CMP, Consent Mode). Zgoda nie uchyla zakazów platform.
3. URL, tytuły, nazwy zdarzeń i parametry bez chorób, zabiegów, nazwisk lekarzy specjalistów, leków. Bez PII.
4. Wyłączone automatyczne zaawansowane dopasowanie (Meta) i enhanced conversions (Google). Bez uploadu list pacjentów i konwersji offline: Google wprost zabrania przesyłania konwersji z kategorii wrażliwych. [PIERWOTNE] (G7)
5. Zwykły tag konwersji Google na neutralne działanie (kliknięcie telefonu, neutralna strona podziękowania): do rozważenia; polityka cytowana w pkt 4 dotyczy enhanced conversions i uploadów. [DO POTWIERDZENIA]
6. Wynik biznesowy liczyć po stronie placówki: UTM kampanii, numery śledzące per kanał (bez nagrywania bez podstawy), pytanie „skąd Pan/Pani o nas wie", zbiorcze zestawienia tygodniowe bez danych osób wysyłanych do platform.
7. Testy przyrostowe geograficzne zamiast remarketingu.

Tło ryzyka: fiński organ ukarał aptekę internetową za przekazywanie danych o lekach do Google i Meta (opisane w Biuletynie UODO 7–8/2025). [WTÓRNE] (R1). Nie znaleziono polskiej decyzji UODO o pikselu w przychodni.

### 12. Struktura kampanii dla przychodni (rekomendacja warsztatowa, [DO POTWIERDZENIA] testami)

Google:
- Search brand (nazwa placówki).
- Search usługi: osobna kampania na grupę usług (np. stomatologia, ortopedia, POZ), geotargetowanie realnym promieniem dojazdu, frazy „usługa + miasto/dzielnica", dopasowanie dokładne i do wyrażenia; broad dopiero przy wiarygodnym sygnale konwersji.
- Wykluczenia: nazwy leków Rx, „darmowy", „NFZ" (jeśli tylko prywatnie), „praca", „forum", „domowe sposoby".
- Zasoby: lokalizacja (GBP), połączenia, linki do podstron, rozszerzenia bez obietnic efektu.
- PMax i Demand Gen ostrożnie: brak własnych list, ryzyko ograniczeń, słaba kontrola tekstów (wyłączyć automatyczne generowanie zasobów i rozszerzanie URL).
- Strategia stawek: przy małej liczbie konwersji maksymalizacja kliknięć z limitem CPC; później konwersje na neutralne zdarzenie.

Meta:
- Mało kampanii, szeroko: lokalizacja + wiek (18+ tam, gdzie wymagane), bez zainteresowań zdrowotnych, bez list pacjentów i lookalike z nich.
- Cel zależny od statusu w Events Manager: bez ograniczeń: Leads; poziom pośredni: ruch / ViewContent / połączenia; pełny: zasięg i ruch.
- 1–2 zestawy na lokalizację, 3–5 kreacji edukacyjnych (lekarz, placówka, dostępność terminów, dojazd).
- Formularze błyskawiczne: tylko imię, telefon, preferowana pora kontaktu; żadnych pytań o objawy. Podstawa i klauzula RODO wymagane.

### 13. Typowe powody odrzuceń i odwołania

| Powód | Platforma | Poprawka |
|---|---|---|
| Sugerowanie cechy odbiorcy („Twoje blizny po trądziku") | Meta | Mówić o usłudze, nie o osobie |
| Targetowanie poniżej 18 lat przy zabiegach, diecie | Meta, TikTok, LinkedIn | Ustawić 18+ |
| Negatywny obraz ciała, zbliżenia na defekt | Meta | Neutralne zdjęcie, kontekst konsultacji |
| Nazwa leku Rx w reklamie, słowie kluczowym lub na stronie | Google | „konsultacja lekarska", usunąć nazwę z landing page'a |
| PRP, komórki macierzyste, „terapia regeneracyjna" | Google | Nie promować; usunąć ze strony docelowej |
| Własne listy / remarketing przy zdrowiu | Google, LinkedIn | Usunąć odbiorców ze wszystkich poziomów kampanii |
| Zablokowana grupa lub konwersja z nazwą choroby | Meta | Nie omijać zmianą nazwy; przebudować bez danych zdrowotnych |
| Niedziałająca lub niezgodna strona docelowa | Google | Naprawić URL, domenę, dostępność dla robota |

Odwołania:
- Google Ads: Policy Manager lub strona Reklamy, „Dispute decision" albo „Made changes to comply". Limit 3 odwołania na reklamę; między ponownymi min. 24 h; od 21.07.2026 z konta nie można odwołać się od decyzji starszych niż 6 miesięcy (kontakt z pomocą). W UE dodatkowe ścieżki z DSA. [PIERWOTNE] (G18)
- Meta: Account Quality lub Business Support Home; można edytować reklamę (nowy przegląd) albo poprosić o ponowną ocenę. [WTÓRNE] (M11)
- GBP: jedno odwołanie, więc najpierw poprawić profil i skompletować dokumenty. [PIERWOTNE] (G17)

Wzór uzasadnienia: „Reklama dotyczy usług [rodzaj] świadczonych przez podmiot leczniczy [nazwa, numer w rejestrze]. Nie wskazuje cech zdrowotnych odbiorcy, nie zawiera nazw leków na receptę ani obietnic efektu. Wprowadzone zmiany: [lista]. Prosimy o ponowną ocenę." Pisać tylko to, co prawdziwe.

### Dopisek 2026-12-12 (tygodniowa aktualizacja)

- Google Ads, Healthcare and medicines (ogł. 4.11.2026): nowa ścieżka certyfikacji telemedycyny dla akredytowanych w NABP, tylko USA, Kanada, Wielka Brytania; PL bez zmian. [PIERWOTNE https://support.google.com/adspolicy/answer/18794834 , odczyt 2026-12-12] Wcześniej (22.07.2026, od sierpnia 2026) podobne poluzowanie tylko dla Hiszpanii (LegitScript + certyfikat Google; leki Rx nadal zakazane w reklamie). [PIERWOTNE https://support.google.com/adspolicy/answer/17219940]
- Google Ads, Personalized advertising (ogł. 11.11.2026): doprecyzowanie zakazu targetowania po zainteresowaniu kategoriami zakazanymi w sieci reklamowej. [PIERWOTNE https://support.google.com/adspolicy/answer/18873108] Alkohol na YouTube (od 30.10.2026): Polska wyłączona z personalizacji reklam alkoholu; targetowanie informacji zdrowotnych o alkoholu nadal zakazane (istotne dla poradni uzależnień). [PIERWOTNE https://support.google.com/adspolicy/answer/17598957]
- Google Ads, Unacceptable business practices (ogł. 11.11.2026): reklamy podszywające się z użyciem AI pod osoby publiczne zakazane także wtedy, gdy mają oznaczenie AI (dotyczy deepfake'ów znanych lekarzy w reklamach estetyki i suplementów). [PIERWOTNE https://support.google.com/adspolicy/answer/18891933]
- Google, YouTube i Discover (1.12.2026): usunięto tekst o „editorial quality checks”, egzekwowanie bez zmian; nic o zdrowiu. [PIERWOTNE https://support.google.com/adspolicy/answer/16415566]
- TikTok, Weight management and body image (maj 2026, strona „Last updated: June 2026”): globalnie zakaz przesadnych lub szkodliwych twierdzeń o masie ciała, negatywnego obrazu ciała, zawstydzania wyglądem i sugerowania, że wygląd decyduje o pewności siebie, atrakcyjności, sukcesie lub samopoczuciu. [PIERWOTNE https://ads.tiktok.com/help/article/update-to-weight-management-and-body-image-policy-may-2026]
- TikTok, Weight loss and muscle gain (lipiec 2026): w EMEA, NA, LATAM mogą być dopuszczone reklamy suplementów na kontrolę masy ciała przy targetowaniu wiekowym i licencjach lokalnych; czy dotyczy PL: [DO POTWIERDZENIA]. [PIERWOTNE, strona ucięta https://ads.tiktok.com/resources/help/article/update-to-weight-loss-and-muscle-gain-policy-july-2026]
- TikTok Healthcare and pharmaceuticals: bez zmian („Last updated: September 2026”); change log 2026 w X–XII tylko hazard. [PIERWOTNE, odczyt 2026-12-12]
- ZnanyLekarz (zasady opinii): bez zmian [PIERWOTNE https://pro.znanylekarz.pl/zaufane-opinie]. Google Business Profile: ostatnia znana zmiana zasad opinii z kwietnia 2026 (już w §6). [WTÓRNE]
- Meta: stron Transparency Center nie dało się odczytać narzędziem (zwracają sam tytuł); porównania z 09 w tym przebiegu brak. Uwaga na niespójność dat: w tym pliku „22.07.2026”, w dopisku końcowym i w 09 „23.07.2026” — obie wersje pozostawione, [DO POTWIERDZENIA] przy najbliższym ręcznym odczycie strony. Pierwotne brzmienie zasad Meta: plik 09 (stan 12.12.2026).

## Zmiany w toku i terminy

| Co | Kiedy | Monitorować |
|---|---|---|
| Meta Health and Wellness (ostatnia data na stronie: 22.07.2026) | bieżąco | https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/ |
| Meta: kategorie źródeł danych, możliwe rozszerzenie blokad na kolejne zdarzenia [DO POTWIERDZENIA] | 2027 | Events Manager konta, e-maile od Mety |
| Google Ads: zmiany polityk | bieżąco | https://support.google.com/adspolicy/ (Change log) |
| TikTok: zmiany polityk | bieżąco | https://ads.tiktok.com/help/article/tiktok-ad-policy-change-log-2026 |
| AI Act art. 50: stosowany od 2.08.2026; dla oznaczania technicznego starszych systemów okres do 2.12.2026 (status przyjęcia omnibusa niepewny) [WTÓRNE] | sprawdzić w Dz.Urz. UE | https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act |
| Meta w UE: mniej spersonalizowane reklamy, nadzór KE | 2027 | komunikaty KE i Mety |

## Reguły dla kontroli i tworzenia treści

Wolno (platformy; prawo sprawdzić osobno):
- „Konsultacja dermatologiczna w [miasto]. Umów termin."
- „Leczenie kanałowe pod mikroskopem. Gabinet w [dzielnica]." (jeśli prawdziwe)
- „Poradnia diabetologiczna: przyjmujemy od poniedziałku do piątku."
- „O wskazaniach i przeciwwskazaniach decyduje lekarz podczas konsultacji."

Nie wolno:
- Zwracać się do odbiorcy jak do chorego lub osoby z defektem.
- Obiecywać efektu, bezbolesności, bezpieczeństwa „na 100%".
- Wymieniać leków Rx w Google (reklama, słowa, landing).
- Promować PRP i komórek macierzystych w Google.
- Remarketingować pacjentów i odwiedzających strony o zabiegach.
- Nagradzać za opinie.

Warunki:
- Zabiegi estetyczne i odchudzanie: 18+ wszędzie.
- „Przed i po": nawet gdy platforma dopuszcza, najpierw ocena prawna (PL). Domyślnie blokada w kontroli.
- Wizerunek i głos z AI: ujawnić; nie tworzyć fikcyjnych lekarzy, pacjentów ani wyników.

Odpowiedzi na opinie (bez potwierdzania, że autor był pacjentem):
- „Dziękujemy za opinię."
- „Traktujemy takie sygnały poważnie. Ze względu na poufność nie omawiamy spraw publicznie. Prosimy o kontakt: [kontakt placówki]."

## Frazy do słownika

K = krytyczne (blokada), W = ważne (poprawić), D = do przejrzenia. Regex bez rozróżniania wielkości liter.

| Fraza / regex | Poziom | Podstawa | Zamiennik |
|---|---|---|---|
| `botoks|botox|toksyn[aąy] botulinow|botulin` | K w Google i TikTok | G2, T1 | „konsultacja z lekarzem medycyny estetycznej" (bez nazwy leku) |
| `ozempic|wegovy|mounjaro|semaglutyd|tirzepatyd|izotretynoin` | K (Google) | G2, G3 | „konsultacja lekarska w sprawie leczenia otyłości / trądziku" (sprawdzić przegląd) |
| `\bPRP\b|osocz[ea] bogatopłytkow|komórk\w* macierzyst|terapi\w* komórkow|egzosom` | K (Google; egzosomy [DO POTWIERDZENIA]) | G4 | nie reklamować |
| `e-?recept\w*( online)?|recepta (online|przez internet)` | K (Google) | G1, G4 [DO POTWIERDZENIA] | „konsultacja lekarska" |
| `(czy )?(masz|cierpisz|zmagasz się|męczy cię|dokucza ci)\b` | W/K (Meta) | M1 | „Diagnostyka i leczenie [obszar]" |
| `\b(twoj[aeą]|twój|twoje|twoich)\b.{0,30}(trądzik|zmarszczk|nadwag|otyłoś|depresj|łysieni|blizn|cukrzyc|ból)` | K (Meta) | M1 | forma bezosobowa |
| `pozbądź się|wstydzisz się|brzydk\w*|kompleks\w*` | W | M2, M3 | neutralny opis usługi |
| `przed i po|metamorfoz\w*` | W (platformy), prawnie do oceny | M2, M3 | zdjęcie gabinetu, lekarza |
| `gwarancj\w* efekt|100 ?% (skutecz|bezpiecz)|bezbolesn\w*|natychmiastow\w* efekt|trwale usu` | K | M2, T1, L1; prawo | usunąć obietnicę |
| `schudnij \d+ ?kg` | K | M3, L1 | „konsultacja dietetyczna" |
| `(rabat|zniżk\w*|gratis|prezent|voucher).{0,40}opini|opini\w*.{0,40}(rabat|zniżk|gratis)` | K | G10, Z1 | „Będziemy wdzięczni za szczerą opinię." |
| `(5|pięć) gwiazdek` w prośbie o opinię | K | G10 | prośba bez sugerowania oceny |

## Luki i legalne możliwości

- Treści edukacyjne o objawach i leczeniu (bez nazw leków Rx w reklamie Google, bez przypisywania cechy odbiorcy): niskie ryzyko platformowe, prawo reklamy do sprawdzenia.
- Targetowanie kontekstowe (Search, tematy, miejsca docelowe) i segmenty predefiniowane Google zastępują remarketing. [PIERWOTNE] (G5)
- SEO i GBP jako główne źródło pacjentów, bo nie zależą od ograniczeń sygnałów reklamowych. [DO POTWIERDZENIA, rekomendacja]
- Informacja o leku Rx w celu niepromocyjnym (ostrzeżenia, zdrowie publiczne) jest w polityce Google dopuszczona; nie używać tego wyjątku do ukrytej reklamy. Ryzyko: odrzucenie i naruszenie prawa farmaceutycznego.
- Nie rekomenduje się: maskowania zdarzeń, osobnych domen „czystych" dla przeglądu, cloakingu, przemianowywania konwersji. To obchodzenie zasad i grozi utratą kont.

## Czego nie udało się ustalić

- Oryginalnego brzmienia polityk Mety (Health and Wellness, Personal attributes, Sensitive Health Information, zakazane dane). Jedna próba pobrania z innym identyfikatorem klienta została zablokowana przez zabezpieczenia narzędzia i nie była ponawiana.
- Jak Meta klasyfikuje i ogranicza polskie placówki; czy UE ma odrębne reguły.
- Dokładnego skutku rewizji z 22.07.2026 dla „przed i po".
- Statusu Polski w TikTok Ads (brak na liście w polityce zdrowotnej).
- Zasad YouTube dotyczących organicznych treści o zabiegach estetycznych i dostępności YouTube Health w PL.
- Aktualnego regulaminu ZnanyLekarz (pełny tekst, usuwanie profilu, płatne profile).
- Czy zwykłe śledzenie konwersji Google na stronach przychodni bywa ograniczane poza enhanced conversions i uploadami.
- Zgodności z art. 14 ustawy o działalności leczniczej, KEL, Prawem farmaceutycznym i RODO (poza zakresem tego pliku).

## Źródła i pobrane pliki

Dostęp: 2026-12-06. Plików PDF nie pobierano.

Meta (wszystkie [WTÓRNE]):
- M1 https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/ (streszczenie z wyszukiwarki)
- M2 https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/ (streszczenie z wyszukiwarki)
- M3 https://www.zappush.com/blog/why-meta-doesnt-allow-before-and-after-images-in-health-ads
- M4 https://www.facebook.com/business/help/361948878201809 ; https://developers.facebook.com/docs/marketing-api/reference/custom-conversion/ (streszczenia)
- M5 https://codedlevel.com/research/meta-health-data-restrictions ; https://joindatacops.com/resources/meta-health-wellness-restrictions-explained/
- M6 https://sagapixel.com/meta-ads/facebook-ads-3-tiers/
- M7 https://developers.facebook.com/blog/post/2021/12/08/updating-metas-detailed-targeting-options/
- M8 https://cittago.com/blog/meta-less-personalised-ads-eu-filings-2026/
- M9 https://www.adgenz.ai/blog/meta-ai-ad-labels-2026
- M10 https://help.instagram.com/1055538028699165 ; https://transparency.meta.com/policies/community-standards/restricted-goods-services/
- M11 https://www.facebook.com/business/help/1210227555661027

Google:
- G1 https://support.google.com/adspolicy/answer/176031
- G2 https://support.google.com/adspolicy/answer/15595717
- G3 https://support.google.com/adspolicy/answer/2430794
- G4 https://support.google.com/adspolicy/answer/15596627
- G5 https://support.google.com/adspolicy/answer/143465
- G6 https://support.google.com/adspolicy/answer/16701855
- G7 https://support.google.com/adspolicy/answer/7475709
- G8 https://support.google.com/analytics/answer/14077171
- G9 https://support.google.com/business/answer/3038177
- G10 https://support.google.com/contributionpolicy/answer/7400114
- G11 https://support.google.com/business/answer/3474122
- G12 https://medicalppcagency.com/resources/google-ads-healthcare-policy/ [WTÓRNE]
- G13 https://support.google.com/business/answer/7249669
- G14 https://support.google.com/business/answer/4596773
- G15 https://support.google.com/business/answer/7213077
- G16 https://support.google.com/business/answer/7662907
- G17 https://support.google.com/business/answer/4569145
- G18 https://support.google.com/adspolicy/answer/9338593

TikTok, YouTube, LinkedIn, ZnanyLekarz, inne:
- T1 https://ads.tiktok.com/help/article/tiktok-ads-policy-healthcare-pharmaceuticals
- T2 https://ads.tiktok.com/help/article/tiktok-advertising-policies-industry-entry-europe-uk-israel
- T3 https://ads.tiktok.com/help/article/update-to-cosmetic-surgery-na-march-2026
- Y1 https://support.google.com/youtube/answer/14328491
- Y2 https://health.youtube/features-application/
- L1 https://members.linkedin.com/legal/ads-policy (adres z wyszukiwarki; treść: rewizja 18.11.2025)
- L2 https://conductatlas.com/platform/linkedin/linkedin-ads-agreement/sensitive-data-targeting-prohibition-and-insight-tag-restrictions/
- Z1 https://pro.znanylekarz.pl/zaufane-opinie
- Z2 https://pro.znanylekarz.pl/blog/specjalisci/zasady-moderacji-opinii-o-lekarzach
- Z3 https://www.prawo.pl/zdrowie/lekarza-nadal-mozna-swobodnie-oceniac-w-internecie,261996.html ; https://orzeczenia.nsa.gov.pl/doc/306B3BAAA9.rtf (nieprzeczytane w całości)
- E1 https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act
- R1 https://lejdis-marketing.pl/blog/meta-pixel-na-stronie-medycznej/

Nie zauważono w odczytanych stronach poleceń skierowanych do agenta.

## Meta: zapisy pierwotne (odczyt w przeglądarce 26.11.2026, status [PIERWOTNE])
- Health and Wellness (https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/, zmiana 23.07.2026 [korekta 2026-12-14: właściwa data 22.07.2026, dziennik zmian strony, kopia archiwalna z 5.12.2026]): reklamy produktów i usług zdrowotnych, dietetycznych, odchudzających oraz zabiegów i operacji kosmetycznych tylko do 18+; zakaz stwierdzeń o niższości wyglądu; zakaz zbliżeń na ściskany tłuszcz; zakaz twierdzeń o wyleczeniu chorób z listy (m.in. cukrzyca, łuszczyca, nowotwór, autyzm, alzheimer, parkinson, HIV); zakaz clickbaitu i obietnic efektu w czasie bez zastrzeżeń; dla 18+ dopuszczone „przed i po” ogólnych zabiegów kosmetycznych.
- Personal attributes (https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/): zakaz twierdzenia lub sugerowania cech odbiorcy, w tym zdrowia fizycznego i psychicznego; dozwolone np. „New diabetes treatment available”, zakazane „Do you have diabetes?”.
- Drugs and pharmaceuticals: reklamy leków na receptę tylko w USA, Kanadzie i Nowej Zelandii; OTC zgodnie z prawem lokalnym i 18+.

### Dopisek 2026-12-14 (tygodniowa aktualizacja)

Odczyty 14.12.2026. [P] = źródło pierwotne odczytane w tym przebiegu, [W] = wtórne, [?] = do potwierdzenia. Niczego nie usunięto.

- **Korekta daty Meta Health and Wellness:** dziennik zmian strony (kopia archiwalna z 5.12.2026) ma wpisy „Jul 22, 2026” i „Dec 26, 2024”; ostatnia zmiana to **22.07.2026**, nie 23.07.2026 [PIERWOTNE – kopia archiwalna http://web.archive.org/web/20261205083304/https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness]. Niespójność z dopisku 2026-12-12 rozstrzygnięta; wpisy „23.07.2026” w tym pliku i w 09 zostawione z adnotacją korekty. Odczytu na żywo nadal brak (HTTP 400), więc zmiana między 5 a 14.12.2026 niewykluczona [?].
- **Meta, treść Health and Wellness (kopia archiwalna, jw.):** 18+ dla produktów i usług dietetycznych, zdrowotnych, odchudzania **i przybierania masy** oraz kosmetyki; zakazy: niższość wyglądu, zbliżenie na ściskany tłuszcz, efekt wyłącznie przez noszenie produktu, trwałe wybielanie skóry, wyleczenie chorób z listy, clickbait; dla 18+ dozwolone „przed i po” ogólnych zabiegów kosmetycznych. **Zakazu „przed i po” dla odchudzania i zabiegów przeciwzmarszczkowych w tekście nie ma** — wersje wtórne o takim zakazie uznać za nieaktualne; w Polsce „przed i po” nadal ocenia się pod art. 14 UDL i KEL. Punkty Meta w §1 oznaczone [WTÓRNE] mają teraz potwierdzenie w kopii archiwalnej.
- **Meta Drugs and Pharmaceuticals:** ostatnia zmiana 26.02.2025, bez zmian [PIERWOTNE – kopia archiwalna http://web.archive.org/web/20261205083323/https://transparency.meta.com/policies/ad-standards/restricted-goods-services/drugs-pharmaceuticals/]. **Privacy violations and personal attributes:** ostatnia zmiana 26.06.2024 [kopia z 23.10.2026].
- **Google Ads:** po 12.12.2026 nowe wpisy tylko spoza zdrowia (Prediction Markets Utah 9.12.2026; kryptowaluty Brazylia 16.12.2026); ostatni wpis o zdrowiu: Healthcare and Medicines (November 2026) [P https://support.google.com/adspolicy/topic/16794025].
- **Google AI Overviews / tryb AI:** reklamy **wewnątrz** AI Overviews i trybu AI tylko po angielsku w USA i wybranych krajach anglojęzycznych (Polski brak); reklamy **nad i pod** AI Overviews działają we wszystkich krajach i językach AI Overviews [P https://support.google.com/google-ads/answer/18826097?hl=en-GB]. Nie oferować klientom „reklam w odpowiedziach AI Google” w Polsce.
- **TikTok:** change log „Last updated: November 2026”, ostatni wpis październik 2026 (hazard), grudniowych brak [P https://ads.tiktok.com/help/article/tiktok-ad-policy-change-log-2026] (doprecyzowanie dopisku 12.12). Poluzowanie dla chirurgii estetycznej z 03.2026 tylko USA i Kanada — potwierdzone pierwotnie (wpis T3 z [WTÓRNE] na [P]) [P https://ads.tiktok.com/help/article/update-to-cosmetic-surgery-na-march-2026].
- **YouTube Medical misinformation, Google Business Profile:** bez widocznych zmian (strony bez dat) [P https://support.google.com/youtube/answer/13813322 ; https://support.google.com/business/answer/3038177].
- **ZnanyLekarz:** regulamin obowiązuje od 15.02.2024, ostatnia aktualizacja 14.11.2024 [P https://www.znanylekarz.pl/regulamin]; zasady opinii bez zmian.

### Dopisek 2026-12-21 (tygodniowa aktualizacja)

Odczyty 21.12.2026. [P] = źródło pierwotne odczytane w tym przebiegu, [W] = wtórne, [?] = do potwierdzenia. Niczego nie usunięto.

- **Google Ads, Healthcare and medicines:** ogłoszenie z 14.12.2026, zmiana „w styczniu 2027” bez dnia [P https://support.google.com/adspolicy/answer/18876139]. Leki OTC można promować zgodnie z prawem lokalnym; doprecyzowane będą treści wymagające certyfikacji i zasady krajowe. Zakazu nazw leków Rx dla Polski ogłoszenie nie znosi. Po publikacji odczytać ponownie https://support.google.com/adspolicy/answer/176031. Uzupełnia zapis z 14.12 „ostatni wpis o zdrowiu: November 2026”.
- **Reklamy w ChatGPT:** dla Polski samoobsługa ma status „Available” [P https://help.openai.com/en/articles/20001245-chatgpt-ads-availability], ale zasady OpenAI (9.12.2026) mówią, że reklamy opieki zdrowotnej i leków poza USA są co do zasady zakazane („generally prohibited”) [P https://openai.com/policies/ad-policies/]. Nie oferować placówkom w Polsce. Reklama samej agencji B2B: [?]. Zmiana 2026-12-28: wersja v1.8 z 21.12.2026, wniosek bez zmian.
- **Meta:** porównanie kopii strony zbiorczej z 5.12 i 20.12.2026 nie wykazało zmian w streszczeniach zasad zdrowotnych [P kopia http://web.archive.org/web/20261220045418/https://transparency.meta.com/policies/ad-standards/]. Pełnych podstron Health and Wellness i Drugs po 5.12 nie potwierdzono [?]. Discriminatory practices: ostatnia zmiana 20.12.2024 (kopia z 14.12.2026).
- **KE wobec Meta:** 30.11.2026 wiążące zobowiązania, m.in. pole na wyjaśnienie i do 3 plików w odwołaniu, wdrożenie w 4 miesiące [P https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2616]; czy obejmie odrzucone reklamy [?]. 3.12.2026 ustalenia wstępne o reklamach oszukańczych [P https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2670].
- **Mniej spersonalizowane reklamy (M8):** wybór dla użytkowników w UE od stycznia 2026, status z [WTÓRNE] na [P https://digital-markets-act.ec.europa.eu/meta-commits-give-eu-users-choice-personalised-ads-under-digital-markets-act-2025-12-08_en]; zdanie o doborze kontekstowym zostaje [WTÓRNE].
- **TikTok:** kara KE 1,91 mld EUR (DSA, 17.12.2026) za uzależniający projekt; bez nowych obowiązków dla reklamodawców [P https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2854]. Zasady reklam bez wpisów z grudnia; Healthcare nadal bez Polski.
- **ZnanyLekarz:** profil usuwany na żądanie „w rozsądnym terminie”, chyba że serwis uzna nadrzędny interes; dotyczy też niezarejestrowanych [P https://www.znanylekarz.pl/public/doc/pl/2024_02_regulamin_serwisu_znanylekarz.pdf]. Częściowo domyka lukę o usuwaniu profilu.
- **Bez zmian:** YouTube, Google Business Profile, Google personalized advertising. Commerce Audiences (18.01.2027) nie dotyczy EOG.

### Dopisek 2026-12-28 (tygodniowa aktualizacja)

Odczyty 28.12.2026. [P] = źródło pierwotne odczytane w tym przebiegu, [W] = wtórne, [?] = do potwierdzenia. Niczego nie usunięto.

- **Meta, formularze (Lead Ads):** bez uprzedniej pisemnej zgody Mety nie wolno pytać o zdrowie, leczenie, choroby i niepełnosprawność ani o ubezpieczenie (także o sam fakt posiadania) [P kopia archiwalna: Meta, Advertising Standards, sekcja Lead Ads, kopia z 24.12.2026 http://web.archive.org/web/20261224050043/https://transparency.meta.com/policies/ad-standards/]. Pełna lista w 09. Fraza V05.
- **Meta, reklamy społeczne i polityczne:** od 6.10.2025 nie są w UE emitowane [P https://about.fb.com/news/2025/07/ending-political-electoral-and-social-issue-advertising-in-the-eu/]. Kampania profilaktyczna uznana za „social issue” nie wyświetli się w Polsce, a autoryzacja nie pomoże; czy konkretna kampania zostanie tak uznana: [?].
- **OpenAI, zasady v1.8 (21.12.2026)** [P https://openai.com/policies/ad-policies/]: brak reklam przy treściach o wrażliwych sprawach zdrowotnych, także omawianych ogólnie; adres reklamy i strona docelowa nie mogą linkować do Instagrama ani wprost do czatu. Zakaz reklam zdrowotnych poza USA bez zmian: nie oferować placówkom.
- **Google Healthcare and medicines:** nadal „In January 2027”, bez dnia [P https://support.google.com/adspolicy/answer/18876139]. **TikTok:** nowe wpisy tylko o hazardzie [P https://ads.tiktok.com/help/article/tiktok-ad-policy-change-log-2026].
- **Google Search, core update:** zapowiedziany na styczeń 2027 (bez dnia); poprzednie 10–24.11 i 2–18.12.2026 [P https://status.search.google.com/incidents.json].
- **Bez widocznych zmian:** YouTube, Google Business Profile, LinkedIn, zasady opinii ZnanyLekarz. Pełnych podstron Meta po 5.12.2026 nie odczytano.
