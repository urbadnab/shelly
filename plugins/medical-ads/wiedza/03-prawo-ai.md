# Prawo AI dla agencji marketingu medycznego

Stan na: 2026-12-28

## Najważniejsze w 10 punktach

1. Wytyczne Komisji do art. 50 są opublikowane po polsku (C/2026/6005, Dz.Urz. UE 12.11.2026; przyjęte 20.07.2026 wg opracowań). Nie są wiążące. [PIERWOTNE]
2. Realistyczna postać wygenerowana przez AI (fikcyjna „pacjentka”, „lekarz”, awatar) mieści się w pojęciu „osoby” w definicji deepfake. Fikcyjność nie zwalnia z etykiety. [PIERWOTNE]
3. Tekst reklamowy jest poza obowiązkiem dla tekstów tylko wtedy, gdy nie zawiera oświadczeń np. o zdrowiu. W marketingu medycznym trzeba więc albo oznaczać tekst AI, albo udokumentować merytoryczną weryfikację i odpowiedzialność redakcyjną. [PIERWOTNE]
4. Agencja używająca AI jest podmiotem stosującym. Klient, który tylko zleca i nie decyduje o użyciu AI, nim nie jest. [PIERWOTNE]
5. Kodeks praktyk (10.06.2026) uznany za odpowiedni: opinia Komisji 8.07.2026 i Rady ds. AI dzień później. Ikony UE są dobrowolne; sama ikona nie daje zgodności. [PIERWOTNE]
6. Od 2.12.2026 stosuje się już zakaz z art. 5 ust. 1 lit. ba i bb, a okres przejściowy dla znakowania maszynowego (art. 50 ust. 2) upłynął. [PIERWOTNE]
7. Dla MŚP maksymalna kara to niższa z dwóch wartości (kwota albo procent obrotu), art. 99 ust. 6. [PIERWOTNE]
8. KRiBSI: ustawa obowiązuje od 11.08.2026, kontrole, postępowania, kary i opinie indywidualne od 28.10.2026. Opinia indywidualna kosztuje 150 zł i wiąże organy. [PIERWOTNE]
9. O tym, czy bot jest wyrobem medycznym, decyduje przewidziane zastosowanie, także wynikające z materiałów i oświadczeń promocyjnych (art. 2 pkt 12 MDR). Hasło agencji może zrobić z bota wyrób. [PIERWOTNE]
10. Art. 12 KEL pozwala lekarzowi używać AI w diagnostyce, leczeniu i profilaktyce tylko z informacją, zgodą, algorytmem dopuszczonym i certyfikowanym oraz decyzją lekarza. [PIERWOTNE]

## Szczegóły

Skróty źródeł (odczyt 6.12.2026):
- **AIA**: rozp. 2024/1689, http://publications.europa.eu/resource/celex/32024R1689 (tekst pierwotny, czytać razem z Omnibusem).
- **OMN**: rozp. 2026/1744 z 8.07.2026, Dz.Urz. UE L 24.07.2026, http://publications.europa.eu/resource/celex/32026R1744
- **WYT**: wytyczne C/2026/6005, http://data.europa.eu/eli/C/2026/6005/oj
- **KOD**: https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content (PDF: https://ec.europa.eu/newsroom/dae/redirection/document/129555)
- **USI**: Dz.U. 2026 poz. 1003, https://api.sejm.gov.pl/eli/acts/DU/2026/1003/text.pdf

Uwaga techniczna: EUR-Lex bywa pusty dla `curl`, ale `curl -H "Accept: application/xhtml+xml" -H "Accept-Language: pol" http://publications.europa.eu/resource/celex/<CELEX>` oddaje pełny tekst.

### 1. AI Act po 2026/1744

**Art. 4 (kompetencje)** [PIERWOTNE: OMN]
- Dostawcy i podmioty stosujące „podejmują środki, które wspierają rozwój kompetencji w zakresie AI” u personelu i osób działających w ich imieniu (też freelancerów).
- Nie trzeba zapewniać określonego poziomu u każdej osoby.

**Art. 5 (zakazy)** [PIERWOTNE: AIA, OMN]
- lit. a: techniki podprogowe, celowo manipulacyjne lub wprowadzające w błąd, znacząco zmieniające zachowanie i mogące wyrządzić poważną szkodę.
- lit. b: wykorzystywanie słabości ze względu na wiek, niepełnosprawność, sytuację społeczną lub ekonomiczną, z takim samym progiem szkody.
- lit. ba (od 2.12.2026): realistyczne materiały z intymnymi częściami ciała lub czynnościami seksualnymi identyfikowalnej osoby bez dobrowolnej, konkretnej, świadomej, jednoznacznej i wyraźnej zgody. Ust. 1b: manipulacja, która nie zwiększa ekspozycji ani nie zmienia charakteru czynności, nie jest manipulacją w tym sensie. Istotne dla ginekologii estetycznej, chirurgii piersi i zdjęć „przed i po”. Zmiana 2026-12-12: KE opublikowała 2.12.2026 projekt wytycznych (addendum) do lit. ba i bb, uwagi do 8.01.2027 22:00 CET; projekt, nie stanowisko KE. Pkt 59: zakres to realistyczne przedstawienia m.in. genitaliów, okolicy łonowej, odbytu, odsłoniętych pośladków, odsłoniętych piersi kobiecych, sutków i otoczek; częściowe zasłonięcie lub kadrowanie nie wyłącza zakazu; bielizna lub kostium bez odsłonięcia nie są objęte. Pkt 66–67: nie obejmuje osób nieidentyfikowalnych ani nierealistycznych przedstawień artystycznych. Pkt 68–69: wyjątek medyczny tylko dla diagnozy i leczenia (np. symulacje anatomiczne, obrazowanie) — marketing („przed i po” przerabiane AI) się w nim nie mieści (ocena). Zgoda musi dotyczyć konkretnie generowania lub modyfikacji AI; ogólna klauzula ani zgoda na samo zdjęcie nie wystarcza. [PIERWOTNE projekt https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-practices-ai-systems-generating-non-consensual-intimate ; PDF https://ec.europa.eu/newsroom/dae/redirection/document/135633 ; KRiBSI https://www.gov.pl/web/kribsi/dolacz-do-konsultacji-wytycznych-dotyczacych-nowych-zakazanych-praktyk , odczyt 2026-12-12]
- lit. bb (od 2.12.2026): materiały przedstawiające seksualne wykorzystywanie dzieci.

**Art. 50 (przejrzystość, od 2.08.2026)** [PIERWOTNE: AIA, OMN, WYT]
- ust. 1 (dostawca): informacja o rozmowie z AI, chyba że to oczywiste.
- ust. 2 (dostawca): maszynowe oznaczenie wyników. Systemy sprzed 2.08.2026 miały czas do 2.12.2026 (art. 111 ust. 4).
- ust. 3: informowanie przy rozpoznawaniu emocji i kategoryzacji biometrycznej.
- ust. 4 akapit 1 (stosujący): ujawnienie deepfake. Łagodniej przy dziełach wyraźnie artystycznych, satyrycznych, fikcyjnych.
- ust. 4 akapit 2: ujawnienie tekstu publikowanego, by informować o sprawach interesu publicznego, chyba że była weryfikacja człowieka lub kontrola redakcyjna i ktoś ponosi odpowiedzialność redakcyjną.
- ust. 5: jasno i wyraźnie, najpóźniej przy pierwszej interakcji lub styczności, z wymogami dostępności.
- ust. 7 po Omnibusie: Komisja ocenia kodeksy praktyk; zniesiono zatwierdzanie ich aktem wykonawczym.
- Treści wytworzonych (obraz, audio, wideo) przed 2.08.2026 nie trzeba oznaczać wstecz. Tekst sprzed tej daty opublikowany po niej trzeba (WYT pkt 154).

**Art. 99 (kary)** [PIERWOTNE: AIA, OMN]
- art. 5: do 35 mln EUR lub 7% obrotu (wyższa).
- art. 50 (ust. 4 lit. g): do 15 mln EUR lub 3%.
- nieprawdziwe informacje dla organów: do 7,5 mln EUR lub 1%.
- ust. 6: MŚP płaci najwyżej niższą z tych dwóch wartości.
- ust. 6a (nowy): dla małych spółek o średniej kapitalizacji to samo przy karach z ust. 4 i 5.
- ust. 7: przy wymiarze liczą się m.in. waga, wielkość firmy, współpraca, wdrożone środki, umyślność.

**Art. 113 (terminy)** [PIERWOTNE: OMN]
- 2.02.2025: rozdziały I i II (poza lit. ba, bb i ust. 1a, 1b).
- 2.08.2026: stosowanie ogólne, w tym art. 50.
- 2.12.2026: art. 5 lit. ba i bb.
- 2.12.2027: wysokie ryzyko z załącznika III. 2.08.2028: wysokie ryzyko z załącznika I (obejmuje wyroby medyczne).

### 2. Wytyczne do art. 50: co zmienia praktykę agencji [PIERWOTNE: WYT]

**Role (pkt 10–17)**
- Pracownicy i freelancerzy agencji nie są osobnymi podmiotami stosującymi.
- Podmiot stosujący w łańcuchu powinien umownie dbać, by etykieta była widoczna u odbiorcy końcowego.
- Firma spoza UE publikująca deepfake w reklamie w UE też podlega.
- Dostawcą chatbota jest ten, kto udostępnia go pod własną nazwą, także po modyfikacji cudzego systemu. Agencja sprzedająca bota „pod swoją marką” bierze obowiązki z ust. 1 i 2.

**Deepfake (pkt 114–116)**
- „Osoby” to także realistyczne awatary i osoby wygenerowane przez AI; „przedmioty” i „miejsca” to też budynki, sprzęt, towary, lokalizacje.
- Ocena jest obiektywna, zamiar wprowadzenia w błąd nie ma znaczenia. Jeśli odbiorcami mogą być seniorzy lub dzieci, wystarczy, że oni mogą się pomylić.
- Zwykle nie deepfake: światło, kolor, szum, usunięcie przechodniów, tło czysto estetyczne, prawdziwy produkt na tle AI (jeśli nie myli co do produktu), rysunek, scena wyraźnie fantastyczna.
- Deepfake wg przykładów: awatar prezesa, AI-wizerunek influencera w reklamie, obraz produktu pokazujący go jako lepszy niż jest.
- Wyjątek artystyczny interpretuje się wąsko. Nie obejmuje filmu w stylu telezakupów z syntetycznymi osobami ani syntetycznego influencera testującego produkt.

**Tekst (pkt 130–138)**
- „Opublikowany”: dostępny dla nieokreślonej liczby osób. Korespondencja i intranet nie.
- Interes publiczny obejmuje m.in. zdrowie publiczne i bezpieczeństwo konsumentów. Przykład objęty: artykuł lifestylowy o wpływie diet na chorobę.
- Poza zakresem: reklama lub opis produktu bez oświadczeń np. o zdrowiu, bezpieczeństwie, zrównoważonym rozwoju; krótkie teksty bez wiedzy, opinii i faktów.
- Weryfikacja: osoba z właściwą wiedzą, co najmniej sprawdzenie prawdziwości. Korekta językowa, sama polityka redakcyjna lub pobieżna akceptacja nie wystarczą.
- Istotna zmiana przez AI po akceptacji kasuje wyjątek.
- Dane i kontakt odpowiedzialnego redakcyjnie powinny być publicznie dostępne.
- Tłumaczenie AI zweryfikowane przez człowieka mieści się w wyjątku.

**Chatbot (pkt 36–45)**
- Chatbot na stronie lub w pomocy nie korzysta z wyjątku „to oczywiste”.
- Nie wystarczy: sam regulamin lub link, samo słowo „asystent”, ogólne „strona korzysta z AI”, same metadane, „używamy LLM”.
- Zwykle wystarcza jedno wyraźne powiadomienie przed rozmową; przy seniorach, dzieciach i wyższym ryzyku przypomnienia i stały znacznik. Voicebot: komunikat głosowy na początku.

### 3. Kodeks praktyk i ikony UE

- Sekcja 1: dostawcy (znakowanie, wykrywanie). Sekcja 2: podmioty stosujące (etykiety). [PIERWOTNE: KOD]
- Status: uznany za odpowiedni; ok. 190 sygnatariuszy do końca lipca 2026. [PIERWOTNE: KOD; opinia: https://digital-strategy.ec.europa.eu/en/library/commission-opinion-assessment-code-practice-transparency-ai-generated-content]
- Projekt etykiety (sygnatariusze, środek 1.1): główny element to skrót „AI” (w języku narodowym, jeśli wymaga tego prawo językowe). Czy polskie przepisy o języku wymagają „SI” lub dopisku: [DO POTWIERDZENIA]; bezpiecznie dodać polski podpis.
- Umiejscowienie (1.2): widoczne bez klikania, wtopione w treść lub równoważna nakładka, np. prawy górny róg; wideo: na początku, w miarę możliwości powtarzane i po przerwach; audio: komunikat słowny na początku; tekst: nad tekstem lub przy nagłówku. [PIERWOTNE]
- Kontekst medyczny jest wymieniony jako wrażliwy przy projektowaniu etykiety. [PIERWOTNE]
- Procesy (zobowiązanie 2 i 4): proporcjonalna dokumentacja, szkolenie, poprawianie braków; dla wyjątku redakcyjnego: imię, rola i kontakt odpowiedzialnego oraz opis procesu (nie trzeba rejestrować każdego tekstu). [PIERWOTNE]
- Ikony: „AI” podstawowa, „w pełni wygenerowane”, „częściowo zmodyfikowane”; darmowe także dla niesygnatariuszy; nie dowodzą same zgodności. https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content (SVG: https://ec.europa.eu/newsroom/dae/redirection/document/129546, PNG: .../129547) [PIERWOTNE]

### 4. Polska: ustawa i KRiBSI

- Wejście w życie 11.08.2026; art. 8–18 i rozdziały 3–5, 8, 9 od 28.10.2026. [PIERWOTNE: USI art. 127 i metadane API Sejmu]
- Kary nakłada Komisja według AI Act (art. 104); obniżka 10–50% po wykonaniu działań z ostrzeżenia (art. 107); odwołanie do SO w Warszawie (art. 109). Utrudnianie kontroli: ograniczenie wolności albo grzywna (art. 112). [PIERWOTNE]
- Opinie indywidualne (art. 8–13): wniosek także o zdarzenie przyszłe, 150 zł, 30 dni (60 przy skomplikowanych), milczenie oznacza zgodę ze stanowiskiem wnioskodawcy; opinia wiąże Komisję i organy, których opinii zasięgnięto (art. 13 w związku z art. 12 ust. 2). [PIERWOTNE]
- Przewodnicząca Pamela Krzypkowska (Sejm 18.09.2026, Senat 24.09.2026); pierwsze posiedzenie 28.10.2026; w listopadzie nabory do biura. [WTÓRNE: https://www.prawo.pl/biznes/pamela-krzypkowska-przewodniczaca-kribsi,1553478.html, https://www.bankier.pl/wiadomosc/Polska-ma-polskiego-szeryfa-od-AI-Senat-zatwierdzil-szefowa-nowego-urzedu-9202005.html]
- Decyzji o karach za art. 50 nie znaleziono. [DO POTWIERDZENIA]

### 5. UODO

- Wizerunek to dane osobowe; UODO uważa, że obecne prawo nie daje skutecznej ochrony przed deepfake (styczeń 2026). [WTÓRNE z wyników wyszukiwania; strona UODO: https://uodo.gov.pl/pl/644/4111]
- Prezes UODO nakazał Meta czasowe wstrzymanie w Polsce fałszywych reklam z danymi R. Brzoski i O. Mensah. [WTÓRNE (streszczenie wyszukiwarki): https://uodo.gov.pl/pl/138/3268, https://uodo.gov.pl/pl/138/3266]
- Odrębnego stanowiska UODO o AI w marketingu medycznym lub o danych pacjentów w narzędziach AI nie znaleziono. [DO POTWIERDZENIA]
- Deepfake z żyjącą, identyfikowalną osobą wymaga też podstawy z RODO i informacji (WYT pkt 127). [PIERWOTNE] Dane o zdrowiu w bocie lub w promptach to art. 9 RODO (wniosek; tekstu RODO w tej sesji nie odczytywano).

### 6. UOKiK i nieuczciwe praktyki

- Nie znaleziono decyzji ani zarzutów Prezesa UOKiK dotyczących wprost reklamy tworzonej przez AI. [DO POTWIERDZENIA] Teza z blogów, że brak etykiety AI to kryptoreklama z karą do 10% obrotu, nie ma potwierdzenia: nie powtarzać.
- Etykieta AI nie czyni treści zgodną z prawem (motyw 137, WYT pkt 129). [PIERWOTNE]
- Ustawa o przeciwdziałaniu nieuczciwym praktykom rynkowym (Dz.U. 2023 poz. 845): kryptoreklama, fałszywe opinie i nieprawdziwe twierdzenia o leczeniu są praktykami zakazanymi. [PIERWOTNE: https://api.sejm.gov.pl/eli/acts/DU/2023/845/text.pdf]
- Nowelizacja Dz.U. 2026 poz. 1353 wchodzi w życie 27.09.2027. [PIERWOTNE: https://api.sejm.gov.pl/eli/acts/DU/2026/1353/text.pdf]
- Reklama przez influencera lub wirtualną postać wymaga osobnego oznaczenia reklamy, niezależnie od etykiety AI. [WTÓRNE: https://lexvera.pl/oznaczanie-reklam-influencer-uokik/]
- Prawo reklamy działalności leczniczej i KEL obowiązują niezależnie od AI (poza zakresem tego pliku).

### 7. MDR: kiedy bot lub program staje się wyrobem

Źródła: MDR, http://publications.europa.eu/resource/celex/32017R0745; MDCG 2019-11 rev. 1 (czerwiec 2025), https://health.ec.europa.eu/document/download/b45335c5-1679-4c71-a91c-fc7a4d37f12b_en?filename=md_mdcg_2019_11_guidance_qualification_classification_software_en.pdf

- Wyrób to też oprogramowanie przewidziane przez producenta m.in. do diagnozowania, profilaktyki, monitorowania, przewidywania, prognozowania, leczenia lub łagodzenia choroby (art. 2 pkt 1). [PIERWOTNE]
- Przewidziane zastosowanie wynika z etykiety, instrukcji, materiałów i oświadczeń promocyjnych lub sprzedażowych oraz oceny klinicznej (art. 2 pkt 12). [PIERWOTNE]
- Oprogramowanie ogólne i związane ze stylem życia nie jest wyrobem (motyw 19). [PIERWOTNE]
- MDCG: fakturowanie, planowanie personelu, e-mail, komunikatory, aplikacje wellness nie są oprogramowaniem medycznym; systemy z rejestracją terminów same nim nie są; narzędzia łączące wiedzę medyczną z danymi pacjenta w celu zaleceń diagnostycznych lub terapeutycznych są wyrobami. „Proste wyszukiwanie” przestaje być proste, gdy np. wyszukiwanie NLP służy celowi medycznemu. Moduły ocenia się osobno. [PIERWOTNE]
- Reguła 11: informacje do decyzji diagnostycznych lub terapeutycznych to co najmniej klasa IIa (IIb lub III przy poważniejszych skutkach); pozostałe oprogramowanie klasa I. [PIERWOTNE]
- Art. 7: zakaz przypisywania wyrobowi w reklamie funkcji, których nie ma. [PIERWOTNE]

Praktyczny podział (wniosek z powyższego, nie cytat; MDCG nie rozstrzyga wprost o „chatbotach przychodni”):

| Funkcja bota | Ocena |
|---|---|
| godziny, cennik, dojazd, rejestracja, przypomnienia | raczej nie wyrób |
| ogólna informacja o zabiegu z zatwierdzonych treści | raczej nie wyrób, o ile bez porad dla konkretnej osoby |
| pytanie o objawy i wskazanie pilności, specjalisty lub rozpoznania | prawdopodobnie wyrób (min. IIa) |
| dobór zabiegu lub preparatu na podstawie danych albo zdjęcia pacjenta | wysokie ryzyko kwalifikacji, wymaga analizy |

Wyrób z AI wymagający oceny jednostki notyfikowanej będzie systemem wysokiego ryzyka (art. 6 ust. 1 AIA) od 2.08.2028. [PIERWOTNE dla daty]

### 8. KEL i AI

- Art. 12: warunki (informacja, świadoma zgoda, algorytm dopuszczony i certyfikowany, decyzja lekarza). [PIERWOTNE: https://nil.org.pl/uploaded_images/1723037323_kel-2305.pdf]
- Komentarz Komisji Etyki Lekarskiej: zgoda wymagana, gdy AI ma kluczowe znaczenie (np. samodzielnie daje wynik diagnostyczny); przy funkcjach wspomagających nie, choć zaleca się informować. Zgoda może być ustna lub dorozumiana. [PIERWOTNE: https://nil.org.pl/aktualnosci/8700-komentarz-do-znowelizowanego-kel-art-12]
- Art. 12 dotyczy postępowania diagnostycznego, leczniczego i zapobiegawczego, nie tworzenia treści marketingowych. [PIERWOTNE dla brzmienia; wniosek]

### 9. Prawo autorskie do treści AI

- PL: utwór to „przejaw działalności twórczej o indywidualnym charakterze” (art. 1), prawo przysługuje twórcy (art. 8). Wymóg człowieka to utrwalona wykładnia; polskiego wyroku o AI nie znaleziono. [PIERWOTNE dla przepisów: Dz.U. 2025 poz. 24; wykładnia DO POTWIERDZENIA]
- Nowelizacje z 2026 r.: m.in. Dz.U. 2026 poz. 1477 dotyczy wynagrodzenia za użyczenia, nie AI. [PIERWOTNE]
- Niemcy, AG München 142 C 9786/25 z 13.02.2026: brak ochrony logo wygenerowanych z ogólnych promptów; ochrona możliwa tylko przy rozpoznawalnym twórczym wkładzie człowieka (I instancja). [WTÓRNE: https://www.taylorwessing.com/en/insights-and-events/insights/2026/02/once-again-no-copyright-proetection-for-ai-generated-output]
- Czechy, sąd miejski w Pradze 2023: obraz z ogólnego promptu bez ochrony. [WTÓRNE: https://www.morganlewis.com/pubs/2026/06/ai-and-copyright-judicial-landscape-in-germany]
- TSUE C-580/23 (Mio, 4.12.2025): standard oryginalności (nie dotyczy AI). [WTÓRNE]
- TSUE C-250/25 Like Company: opinia rzecznika generalnego 3.11.2026 (chatbot a prawa wydawców prasy), wyroku brak. [WTÓRNE: https://ceadigilaw.org/en/blog/like-company-advocate-general-ai-chatbots-press/] Zmiana 2026-12-12: data opinii i autor (Pierwszy Rzecznik Generalny M. Szpunar) potwierdzone [PIERWOTNE https://curia.europa.eu/site/jcms/p1_1000088866/en/opinion-case-c-250-25-like-company]; treść opinii nadal tylko z omówień.
- Art. 81 pr. aut.: rozpowszechnianie wizerunku wymaga zezwolenia (z wyjątkami ustawowymi). [PIERWOTNE]
- Etykieta lub ikona AI nie przesądza o ochronie autorskoprawnej (WYT pkt 128). [PIERWOTNE]

### 10. USA i UK (skrót)

- Nowy Jork, GBL § 396-b: od 9.06.2026 ujawnienie „syntetycznego wykonawcy” w reklamie, przy rzeczywistej wiedzy; 1 000 USD, potem 5 000 USD; wyjątki m.in. dla reklam wyłącznie audio i tłumaczeń. [WTÓRNE: https://www.cooley.com/news/insight/2026/2026-01-29-new-york-enacts-synthetic-performer-disclosure-law-for-advertisements-including-those-using-generative-ai]
- USA federalnie: brak ogólnego obowiązku etykiety AI; twierdzenia zdrowotne wymagają dowodów (sekcja 5 FTC Act); w lipcu 2026 projekt stanowiska FTC o AI. [WTÓRNE: https://www.coblentzlaw.com/news/genai-in-advertising-and-influencer-marketing-the-legal-framework-2026-update/]
- UK: ASA stosuje te same zasady do twierdzeń wygenerowanych przez AI; zaleca nie sugerować, że chatbot zastępuje terapeutę. [WTÓRNE: https://www.intercepta.ai/blog/ai-generated-advertising-asa-ftc/] Wytycznych MHRA o chatbotach nie sprawdzono.

### 11. Platformy

- Google: od lipca 2026 ustawienie etykiety AI lub własna etykieta na kreacji; wskazane UE, Indie, Nowy Jork; ustawienie nie gwarantuje zgodności. [PIERWOTNE: https://support.google.com/adspolicy/answer/17257106?hl=en]
- Meta: etykieta „AI info”, także automatyczna przy narzędziach Meta. [WTÓRNE: https://commonthreadco.com/blogs/coachs-corner/meta-ai-ad-labels-mandatory-disclosure-ecommerce-2026] TikTok i YouTube nie były weryfikowane w tej sesji.

## Zmiany w toku i terminy

| Termin | Co | Gdzie monitorować |
|---|---|---|
| po 2.02.2027 | Rada ds. AI ma badać interoperacyjność wykrywania znaków wodnych [WTÓRNE] | KOD |
| 27.09.2027 | nowelizacja ustawy o nieuczciwych praktykach (poz. 1353) | api.sejm.gov.pl |
| 2.12.2027 | wysokie ryzyko, załącznik III | EUR-Lex |
| 2.08.2028 | wysokie ryzyko, załącznik I (wyroby medyczne) | EUR-Lex |
| 2027 (prognoza) | wyrok C-250/25 | https://curia.europa.eu |
| bieżąco | prace grup sygnatariuszy, aktualizacja ikon i wytycznych | https://digital-strategy.ec.europa.eu/en/policies/guidelines-ai-transparency-obligations |
| bieżąco | decyzje, wyjaśnienia i opinie KRiBSI; komunikaty UODO i UOKiK | https://uodo.gov.pl/pl/p/aktualnosci, https://uokik.gov.pl, strony MC (adres BIP KRiBSI do ustalenia; zmiana 2026-12-12: BIP w serwisie https://www.gov.pl/web/kribsi (widok stron BIP: https://www.gov.pl/web/kribsi/mapa-strony?show-bip=true); opinii indywidualnych jeszcze nie opublikowano; podstrona https://www.gov.pl/web/kribsi/artykul-50 z polskimi omówieniami wytycznych i kodeksu; powołano Społeczną Radę ds. SI [PIERWOTNE, odczyt 2026-12-12]) |
| 8.01.2027, 22:00 CET | koniec konsultacji projektu wytycznych KE do art. 5 lit. ba i bb (NCIM, CSAM) [PIERWOTNE] | https://digital-strategy.ec.europa.eu |
| 15.01.2027 | koniec konsultacji szablonu oceny wpływu na prawa podstawowe (FRIA, art. 27; dotyczy stosujących systemy wysokiego ryzyka) [PIERWOTNE https://www.gov.pl/web/kribsi/komisja-europejska-zaprasza-do-konsultacji-projektu-szablonu-oceny-wplywu-systemow-ai-na-prawa-podstawowe] | gov.pl/web/kribsi |
| początek 2027 [WTÓRNE, 2026-12-28] | wspólne wytyczne KE i EROD o AI Act i RODO (WYT przypis 37) | https://edpb.europa.eu |

## Reguły dla kontroli i tworzenia treści

**Wolno**
- Retusz techniczny (światło, kolor, szum, kadr), jeśli nie zmienia wyglądu efektu, ciała, produktu ani gabinetu w sposób istotny.
- Ilustracje wyraźnie nierealistyczne bez etykiety z art. 50.
- Teksty AI o zdrowiu bez etykiety, po merytorycznej weryfikacji przez kompetentną osobę i przy wskazanej odpowiedzialności redakcyjnej.
- Bot administracyjny z jasną informacją o AI.

**Warunkowo**
- Realistyczny obraz, głos, wideo (także fikcyjnej osoby, gabinetu, sprzętu): tylko z widoczną etykietą i bez sugestii, że to prawdziwy zespół, pacjent, miejsce lub wynik.
- Awatar lekarza lub pracownika: pisemna zgoda obejmująca AI, zakres i czas, plus etykieta.

**Nie wolno**
- Zdjęć „przed i po” wygenerowanych lub poprawionych przez AI (etykieta tego nie naprawia).
- Syntetycznych pacjentów z opiniami, syntetycznych „lekarzy” polecających zabiegi.
- Klonowania wizerunku lub głosu bez zgody.
- Obiecywać, że bot „diagnozuje”, „dobiera leczenie”, „ocenia objawy”, jeśli nie jest certyfikowanym wyrobem.
- Usuwać oznaczeń i metadanych AI w celu ukrycia pochodzenia.

**Procedura agencji (minimum)**
1. Rejestr: materiał, narzędzie, co zrobiło AI, etykieta, kto zweryfikował, data.
2. Publicznie podany odpowiedzialny redakcyjnie po stronie wydawcy treści.
3. Po akceptacji lekarza żadnych istotnych zmian przez AI bez ponownej akceptacji.
4. Umowa z klientem: kto jest podmiotem stosującym, zachowanie etykiet, zgody wizerunkowe, powierzenie danych.
5. Krótkie szkolenie i zasady AI (art. 4).

**Bezpieczne brzmienia**
- „Obraz wygenerowany przez AI. Nie przedstawia pacjenta ani naszego gabinetu.”
- „Wideo zmodyfikowane przy użyciu AI.”
- „Głos wygenerowany przez AI.”
- „Rozmawiasz z asystentem AI, nie z człowiekiem.”
- „Asystent pomaga w rejestracji i informacjach organizacyjnych. Nie ocenia objawów i nie udziela porad medycznych. W nagłym przypadku zadzwoń pod 112.”
- „Tekst przygotowany z pomocą AI, zweryfikowany merytorycznie przez [imię, nazwisko, tytuł].” (dobrowolne)

## Frazy do słownika

K = krytyczne, W = ważne, D = do sprawdzenia. Poziomy to propozycja redakcyjna.

| Fraza / regex | Poziom | Podstawa | Zamiennik |
|---|---|---|---|
| `(AI\|sztuczna inteligencja\|bot\|asystent)[^.]{0,40}(diagnozuje\|rozpozna\|zdiagnozuje)` | K | MDR art. 2 pkt 1 i 12, art. 7; KEL art. 12 | „pomaga umówić wizytę u specjalisty” |
| `(sprawdź\|oceń) (swoje )?objawy` przy bocie | K | MDR art. 2, reguła 11 | „zapytaj o terminy i zakres wizyt” |
| `(AI\|bot)[^.]{0,30}(dobierze\|zaleci)[^.]{0,20}(zabieg\|lek\|leczenie\|preparat)` | K | jw. | „lekarz dobiera postępowanie po konsultacji” |
| `zastępuje (lekarza\|wizytę\|konsultację\|terapeutę)` | K | MDR art. 7, praktyki wprowadzające w błąd | „nie zastępuje konsultacji” |
| `(przed i po\|efekt zabiegu\|metamorfoza)` + obraz AI | K | UPNPR, WYT pkt 129 | prawdziwy materiał tylko, jeśli dopuszcza go prawo branżowe, albo schemat |
| `(wirtualn\w+\|AI) (lekarz\|doktor\|dentyst\w+\|pacjent\w*)` | W | art. 50 ust. 4, UPNPR | prawdziwy specjalista za zgodą |
| `(symulacja\|wizualizacja) (efektu\|uśmiechu\|twarzy)` | W | art. 50 ust. 4, MDR (możliwa kwalifikacja) | „poglądowy schemat, nie prognoza efektu” |
| `nasz (inteligentny )?asystent` bez „AI” | W | WYT pkt 38 | „asystent AI” |
| `AI[^.]{0,20}(certyfikowan\|medyczn\|klinicznie potwierdz)` | D | wymaga dowodu | nazwa wyrobu i potwierdzone zastosowanie |

## Luki i legalne możliwości

Żadna nie wyłącza prawa reklamy w ochronie zdrowia, RODO, praw do wizerunku ani zasad platform.

1. **Wyjątek redakcyjny dla tekstu.** Warunki: realna weryfikacja faktów, odpowiedzialny redakcyjnie, brak późniejszych zmian AI. Ryzyko niskie. Obejmuje tylko tekst, nie obraz ani wideo.
2. **Tekst czysto ofertowy bez oświadczeń o zdrowiu** (adres, godziny, nowa lokalizacja). Ryzyko niskie; każde zdanie o działaniu zabiegu przenosi go do wyjątku z pkt 1.
3. **Stylizowana ilustracja zamiast fotorealizmu.** Ryzyko niskie.
4. **Prawdziwe zdjęcie na estetycznym tle AI.** Warunek: nie myli co do miejsca, sprzętu, efektu (WYT pkt 116). Ryzyko średnie.
5. **Opinia indywidualna KRiBSI** przy powtarzalnym, spornym formacie. 150 zł, nie rozstrzyga o prawie branżowym.
6. **Przystąpienie do kodeksu i ikony UE.** Przewidywalny standard wykazania zgodności; koszt: dokumentacja.
7. **Bot ściśle organizacyjny** (bez objawów i porad). Warunek: spójne przeznaczenie w produkcie, instrukcjach i reklamie, techniczne blokady. Ryzyko niskie do średniego.
8. **Zwiększenie szans na ochronę autorską:** udokumentowany twórczy wkład człowieka (wybór, kompozycja, istotna obróbka) i klauzule w umowie. Ochrona czystego outputu niepewna.

## Czego nie udało się ustalić

- Stanowiska UODO o AI w marketingu medycznym i o danych pacjentów w narzędziach AI.
- Działań UOKiK dotyczących reklam tworzonych przez AI.
- Decyzji i wyjaśnień KRiBSI, obsady zastępców i adresu BIP. Zmiana 2026-12-28: skład i BIP ustalone, zob. dopisek; decyzji nadal brak.
- Polskiego orzecznictwa o prawie autorskim do treści AI.
- Czy polskie przepisy językowe wymagają polskiego skrótu lub podpisu w etykiecie.
- Dokładnej daty przyjęcia wytycznych (20.07.2026 tylko ze źródeł wtórnych: https://www.twobirds.com/en/insights/2026/european-commission-adopts-final-guidelines-on-ai-act-article-50-transparency-obligations-first-impr). Uwaga 2026-12-28: dopisek z 12.12 w `prawo-ai.md` podaje tę datę za stroną KE; w tym przebiegu nie sprawdzano.
- Aktualnych zasad TikTok i YouTube, wytycznych MHRA.
- Wytycznych Komisji do art. 5 (C(2025) 5052) i przykładów art. 4 nie czytano.

## Źródła i pobrane pliki

| Plik w `../pdf-urzedowe/` | URL | Data | Zawartość |
|---|---|---|---|
| ustawa-systemy-ai-DzU-2026-1003.pdf | https://api.sejm.gov.pl/eli/acts/DU/2026/1003/text.pdf | 6.12.2026 | ustawa o systemach AI |
| ue-kodeks-praktyk-oznaczanie-tresci-ai-2026-06-10.pdf | https://ec.europa.eu/newsroom/dae/redirection/document/129555 | 6.12.2026 | kodeks praktyk |
| mdcg-2019-11-rev1-oprogramowanie.pdf | https://health.ec.europa.eu/document/download/b45335c5-1679-4c71-a91c-fc7a4d37f12b_en?filename=md_mdcg_2019_11_guidance_qualification_classification_software_en.pdf | 6.12.2026 | kwalifikacja oprogramowania |
| nil-kodeks-etyki-lekarskiej.pdf | https://nil.org.pl/uploaded_images/1723037323_kel-2305.pdf | 6.12.2026 | KEL (uchwała z 18.05.2024) |

Pozostałe źródła podane przy punktach. Instrukcji skierowanych do agenta w odczytanych materiałach nie stwierdzono.

### Dopisek 2026-12-14 (tygodniowa aktualizacja)

Odczyty 14.12.2026. [P] = źródło pierwotne odczytane w tym przebiegu, [W] = wtórne, [?] = do potwierdzenia. Niczego nie usunięto.

- **Brak nowych wytycznych, aktów wykonawczych i delegowanych AI Act po 10.12.2026** [P https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai]. Konsultacje projektu wytycznych do art. 5 lit. ba/bb bez przedłużenia: do 8.01.2027, 22:00 CET [P https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-practices-ai-systems-generating-non-consensual-intimate].
- **Ustawa o systemach SI (DU 2026/1003):** ogłoszona 27.07.2026, w życie 11.08.2026; art. 8–18 oraz rozdz. 3–5, 8, 9 od 28.10.2026; brak aktów zmieniających [P https://api.sejm.gov.pl/eli/acts/DU/2026/1003].
- **Omnibus AI (rozp. 2026/1744):** terminy wysokiego ryzyka 2.12.2027 i 2.08.2028 — wiedza aktualna. Nie mylić z Digital Omnibus 2025/0360(COD) (RODO/e-privacy, w PE bez decyzji komisji).
- **Piaskownice regulacyjne:** rozporządzenie wykonawcze (UE) 2026/2487 z 10.11.2026 (Dz.Urz. L 11.11.2026) [P http://publications.europa.eu/resource/celex/32026R2487]. Dla agencji poboczne.
- **Opinia o kodeksie praktyk (art. 50):** ocena KE 8.07.2026, Rada ds. AI dzień później, publikacja 9.07.2026 [P https://digital-strategy.ec.europa.eu/en/library/commission-opinion-assessment-code-practice-transparency-ai-generated-content] — zapis w pliku poprawny.
- **KRiBSI:** materiały z webinaru o AI Act i ustawie (PDF z 11.12.2026), opinii indywidualnych nadal brak [P https://www.gov.pl/web/kribsi/webinar-kribsi-udostepniamy-materialy-edukacyjne-dotyczace-ai-act-i-ustawy-o-systemach-sztucznej-inteligencji].
- **Sklonowany głos w reklamie:** SO w Warszawie, wyrok z 13.11.2026, XXII GW 724/25, nieprawomocny — reklamy na Facebooku z głosem lektora wygenerowanym przez AI bez zgody uznano za naruszenie dóbr osobistych; przeprosiny, zakaz użycia próbek głosu, 30 tys. zł zadośćuczynienia i ok. 17 tys. zł odszkodowania [W https://czasopismo.legeartis.org/2026/12/wykorzystanie-glosu-wygenerowanego-sztuczna-inteligencja-deepfake-lektor-naruszenie-dobr-osobistych-wyrok/ ; wyroku w portalu orzeczeń brak]. Wzmacnia regułę „nie klonować głosu ani wizerunku bez zgody obejmującej AI”. Fraza AI02.
- **Getty Images v Stability AI (UK), [2026] EWCA Civ 1599, 10.12.2026:** apelacja oddalona; wagi modelu nie są „infringing copy” w rozumieniu CDPA [P https://caselaw.nationalarchives.gov.uk/ewca/civ/2026/1599]. Dotyczy trenowania w UK, nie oznaczania treści; reguły bez zmian.
- **UODO vs prokuratura (deepfake):** komunikat UODO z 24.11.2026 — prokuratura uznała, że przeróbka zdjęcia z publicznych źródeł nie jest przetwarzaniem danych; UODO się nie zgadza i złożyło zażalenie [P https://uodo.gov.pl/pl/138/4681]. Ryzyko rozbieżnej praktyki; zasada „podstawa z RODO dla deepfake'a” zostaje.
- **TSUE C-250/25:** opinia RG z 3.11.2026, wyroku brak; treści opinii nie odczytano [?].
- **MDCG 2025-6** (FAQ o relacji MDR/IVDR i AI Act, 06.2025) figuruje na liście MDCG [P https://health.ec.europa.eu/medical-devices-sector/new-regulations/guidance-mdcg-endorsed-documents-and-other-guidance_en]; treści nie czytano — źródło do sprawdzenia przy chatbotach.

### Dopisek 2026-12-21 (tygodniowa aktualizacja)

Odczyty 21.12.2026. [P] = źródło pierwotne odczytane w tym przebiegu, [W] = wtórne, [?] = do potwierdzenia. Niczego nie usunięto.

- **Sklonowany głos, SO Warszawa, 13.11.2026, XXII GW 724/25 — status z [W] na [P sentencja]** (korekta dopisku 14.12: „wyroku w portalu orzeczeń brak”, „ok. 17 tys. zł”): 30 000 zł zadośćuczynienia i **17 280 zł** odszkodowania, przeprosiny, usunięcie materiałów także z biblioteki reklam, zakaz wprowadzania próbek głosu do systemów AI [P https://bip.warszawa.so.gov.pl/uploads/judgments_src/przetworzone/XXII%20Gw%20724.25%20wyrok.pdf]. Uzasadnienia brak; nieprawomocność [W].
- **Art. 50 ust. 2:** okres przejściowy dla starszych systemów **minął 2.12.2026** [P rozp. 2026/1744, art. 111 ust. 4, http://publications.europa.eu/resource/celex/32026R1744 ; KRiBSI https://www.gov.pl/web/kribsi/komunikat-w-sprawie-nowych-obowiazkow-dotyczacych-systemow-sztucznej-inteligencji]. Obowiązek ciąży na dostawcach, nie na stosujących.
- **Art. 5 lit. ba i bb:** stosowane od 2.12.2026, kara do 35 mln EUR lub 7% obrotu [P https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply]. Wprowadzanie do obrotu jest zakazane, gdy taki wynik jest celem systemu albo jest racjonalnie przewidywalny, a brak skutecznych zabezpieczeń (art. 5 ust. 1a). Konsultacje wytycznych do 8.01.2027, 22:00 CET bez zmian.
- **MDCG 2025-6 (06.2025), odczytane** [P https://health.ec.europa.eu/document/download/b78a17d7-e3cd-4943-851d-e02a2f22bbb4_en?filename=mdcg_2025-6_en.pdf]: art. 5 i 50 AI Act stosuje się niezależnie od klasy MDR; wyroby z AI klasy IIa, IIb, III i produkty z zał. XVI to wysokie ryzyko. Wniosek: bot placówki informuje o AI także wtedy, gdy nie jest wyrobem. Dokument podaje dla wyrobów 2.08.2027; po omnibusie jest 2.08.2028.
- **OLG Hamm, 12.05.2026, 4 UKl 3/25 (Aesthetify):** firma odpowiada za chatbota, który podawał nieistniejące tytuły specjalistów, nawet przy poprawnych danych źródłowych [P https://www.olg-hamm.nrw.de/behoerde/presse/Pressemitteilungen/zt-Archiv/2026_Pressearchiv/16_26_PE_KI-Chatbot/index.php]. Prawo niemieckie, dopuszczono rewizję; w Polsce tylko argument porównawczy. Reguła robocza: przed startem testuj bota pytaniami o kwalifikacje, ceny i efekty; tytuły tylko z zamkniętej listy.
- **TSUE C-250/25, opinia RG z 3.11.2026, odczytana** [P http://publications.europa.eu/resource/celex/62025CC0250]: bot zwielokrotnia publikację m.in. wtedy, gdy jej forma wyrazu jest rozpoznawalna i zastępuje oryginał; niewiążąca, wyroku nie znaleziono. Wniosek: tekst AI nie powinien parafrazować cudzych artykułów blisko oryginału.
- **BGH, 17.12.2026, I ZR 281/25 (LAION):** pytania do TSUE o eksplorację tekstów i danych oraz ważność zastrzeżeń [P https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2026/2026255.html]. Bez wpływu na reklamę.
- **Druk 3268 (KK, intymne deepfake'i), w toku:** karalne rozpowszechnianie bez zgody intymnego wizerunku wytworzonego cyfrowo; I czytanie 19.11.2026 [P https://api.sejm.gov.pl/sejm/term10/processes/3268]; wynik komisji z 17.12.2026 nieustalony.
- **OLG Düsseldorf, I-20 W 2/26 (2.04.2026):** brak ochrony obrazu AI bez twórczego wkładu człowieka [W heise.de, tylko z wyszukiwarki]. KRiBSI: brak decyzji i opinii indywidualnych [P gov.pl/web/kribsi].

### Dopisek 2026-12-28 (tygodniowa aktualizacja)

Odczyty 28.12.2026. [P] = źródło pierwotne odczytane w tym przebiegu, [W] = wtórne, [?] = do potwierdzenia. Niczego nie usunięto.

- **Bez zmian w regułach.** Na sprawdzonych listach KE, KRiBSI, UODO i UOKiK nie ma nowych wytycznych, decyzji ani kar dotyczących AI w treściach [P https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai ; https://www.gov.pl/web/kribsi/aktualnosci]. Konsultacje art. 5 lit. ba i bb nadal do 8.01.2027. Wyroku w C-250/25 brak.
- **Wspólne wytyczne KE i EROD o AI Act i RODO:** planowane na początek 2027 r. [W https://www.mlex.com/mlex/data-privacy-security/articles/2552175].
- **Projekt rozporządzenia o zgodności produktów i nadzorze rynku (10.12.2026):** według tytułu zmienia m.in. AI Act; zakres [?], bez skutków dziś [P tylko tytuł http://publications.europa.eu/resource/celex/52026PC1184].
- **Skład KRiBSI** jest na stronie Komisji [P https://www.gov.pl/web/kribsi]; zamyka część luki „obsada i BIP”.
- **Druk 3268:** 17.12.2026 komisja miała w porządku wniosek o skierowanie do podkomisji; wynik nieznany [P https://api.sejm.gov.pl/sejm/term10/committees/NKK/sittings].
