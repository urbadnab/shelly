# Shelly: prawo treści generowanych przez AI (UE, Polska, świat)

Stan bazy: **21.12.2026** (dopiski z tygodniowych aktualizacji 12.12.2026, 14.12.2026 i 21.12.2026 oznaczone datą; wcześniej 6.12.2026: korekty po researchu; szczegóły w pluginie medical-ads, `wiedza/03-prawo-ai.md`). Terminy z 2.12.2026 już obowiązują. Pełne teksty UE: `publications.europa.eu/resource/celex/<CELEX>` z nagłówkami `Accept: application/xhtml+xml` i `Accept-Language: pol`. Uwaga techniczna: EUR-Lex często zwraca pustą stronę dla `curl` i WebFetch (strona ładuje się skryptem); dosłowne brzmienia przepisów UE są w tej bazie, a w raporcie powołuj się na nie z datą odczytu bazy. Teksty z oficjalnych źródeł odczytane 1.12.2026: rozporządzenie (UE) 2024/1689 (AI Act) i rozporządzenie zmieniające (UE) 2026/1744 (Digital Omnibus on AI) z EUR-Lex, ustawa o systemach sztucznej inteligencji z API Sejmu, strona Komisji Europejskiej o kodeksie praktyk. Źródła spoza UE i zasady platform pochodzą głównie z opracowań wtórnych i są oznaczone `[WTÓRNE]`: przed powołaniem się na nie w raporcie sprawdź stronę pierwotną.

Identyfikatory w nawiasach kwadratowych (np. `[AIA50-4]`) służą do odwołań w raportach.

---

## 0. Pytania wstępne (zawsze, dla każdego elementu materiału)

1. **Czy użyto AI?** Do czego: tekst, obraz, dźwięk lub głos, wideo, tłumaczenie, retusz, korekta językowa. Źródła wiedzy: deklaracja autora, profil projektu (sekcja 8), metadane pliku (C2PA lub Content Credentials, IPTC `DigitalSourceType`, znak wodny narzędzia), cechy wizualne.
2. **Kim jest nadawca w rozumieniu AI Act?** Firma lub osoba używająca narzędzia AI zawodowo to **podmiot stosujący** (deployer) `[AIA3-4]`. Twórca narzędzia (OpenAI, Higgsfield, Midjourney, Google) to **dostawca** (provider) `[AIA3-3]`. Użytek czysto osobisty, pozazawodowy jest wyłączony z definicji podmiotu stosującego.
3. **Jaki to rodzaj treści?** Realistyczny obraz, dźwięk lub wideo przypominające istniejące osoby, przedmioty, miejsca, podmioty lub zdarzenia (deepfake) / tekst informujący społeczeństwo o sprawach interesu publicznego / treść wyraźnie artystyczna, satyryczna lub fikcyjna / ilustracja wyraźnie nierealistyczna / drobna edycja.
4. **Kontekst:** reklama komercyjna, informacja lub edukacja publiczna, chatbot na stronie, opinia lub rekomendacja, materiał polityczny lub społeczny.
5. **Czy była weryfikacja człowieka i kto ponosi odpowiedzialność redakcyjną?** Ma to znaczenie dla wyjątku w `[AIA50-4]` akapit 2.
6. **Rynek docelowy:** UE i Polska zawsze, a dodatkowo USA (Nowy Jork, Kalifornia), Chiny, Wielka Brytania, jeśli materiał jest tam kierowany.

---

## 1. AI Act — rozporządzenie (UE) 2024/1689

Tekst: https://eur-lex.europa.eu/legal-content/PL/TXT/HTML/?uri=CELEX:32024R1689 (odczyt 1.12.2026). Zmiany: rozporządzenie (UE) 2026/1744 z 8.07.2026, Dz.U. UE L z 24.07.2026, https://eur-lex.europa.eu/legal-content/PL/TXT/HTML/?uri=OJ:L_202601744 (odczyt 1.12.2026).

### Definicje
- **[AIA3-1] system AI** — system maszynowy działający z różnym poziomem autonomii, który „wnioskuje, jak generować na podstawie otrzymanych danych wejściowych wyniki, takie jak predykcje, treści, zalecenia lub decyzje”.
- **[AIA3-3] dostawca** — rozwija system AI (lub zleca jego rozwój) i wprowadza go do obrotu pod własną nazwą.
- **[AIA3-4] podmiot stosujący** — „wykorzystuje system AI, nad którym sprawuje kontrolę, z wyjątkiem sytuacji, gdy system AI jest wykorzystywany w ramach osobistej działalności pozazawodowej”.
- **[AIA3-60] deepfake** — „wygenerowane przez AI lub zmanipulowane przez AI obrazy, treści dźwiękowe lub treści wideo, które przypominają istniejące osoby, przedmioty, miejsca, podmioty lub zdarzenia, które odbiorca mógłby niesłusznie uznać za autentyczne lub prawdziwe”.

### [AIA50] Art. 50 — obowiązki przejrzystości (stosuje się od 2.08.2026)
- **ust. 1 (dostawcy):** systemy przeznaczone do bezpośredniej interakcji z ludźmi (chatboty, asystenci głosowi) muszą informować, że rozmawia się z AI, „chyba że jest to oczywiste” dla osoby dostatecznie poinformowanej, uważnej i ostrożnej. Dla firmy wdrażającej chatbota na stronie: w praktyce trzeba zapewnić komunikat „Rozmawiasz z asystentem AI”.
- **ust. 2 (dostawcy):** wyniki generatywnej AI (dźwięk, obraz, wideo, tekst) muszą być **oznakowane w formacie do odczytu maszynowego** i wykrywalne jako sztuczne (znaki wodne, metadane, metody kryptograficzne — motyw 133). Wyjątek: funkcja wspomagająca standardową edycję lub brak istotnej zmiany danych wejściowych. **Omnibus:** systemy wprowadzone do obrotu przed 2.08.2026 mają czas do **2.12.2026** (zmiana 2026-12-21: termin minął, okres przejściowy wygasł) (nowy ust. 4 w art. 111 wprowadzony rozporządzeniem 2026/1744).
- **[AIA50-4] ust. 4 (podmioty stosujące — to dotyczy klientów Shelly):**
  - akapit 1: kto używa AI do generowania lub manipulowania obrazami, dźwiękiem lub wideo stanowiącymi **deepfake**, „ujawnia, że treści te zostały sztucznie wygenerowane lub zmanipulowane”. Przy treści będącej częścią pracy lub programu „o wyraźnie artystycznym, twórczym, satyrycznym, fikcyjnym lub analogicznym charakterze” obowiązek ogranicza się do ujawnienia „w odpowiedni sposób, który nie utrudnia wyświetlania lub korzystania z utworu”;
  - akapit 2: kto używa AI do generowania lub manipulowania **tekstem publikowanym w celu informowania społeczeństwa o sprawach leżących w interesie publicznym**, ujawnia, że tekst jest sztuczny — **chyba że** tekst „został poddany weryfikacji przez człowieka lub kontroli redakcyjnej i gdy za publikację treści odpowiedzialność redakcyjną ponosi osoba fizyczna lub prawna”.
- **ust. 5:** informacja ma być przekazana „w jasny i wyraźny sposób, najpóźniej w momencie pierwszej interakcji lub pierwszego stosowania” i spełniać wymogi dostępności.
- **ust. 6 i motyw 137:** spełnienie obowiązku przejrzystości **nie oznacza**, że użycie AI lub jego wyników jest zgodne z prawem. Etykieta „AI” nie uzdrawia reklamy wprowadzającej w błąd.
- **ust. 7 (po Omnibusie):** Komisja ocenia, czy kodeksy praktyk wystarczają do spełnienia ust. 2 i 4.

### [AIA-CoP] Kodeks praktyk w sprawie oznaczania i etykietowania treści generowanych przez AI
Komisja opublikowała ostateczny kodeks 10.06.2026 (strona: https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content, aktualizacja 12.06.2026, odczyt 1.12.2026). Jest dobrowolny i otwarty do podpisu. Sekcja 1 dotyczy znakowania przez dostawców, sekcja 2 etykietowania deepfake'ów i tekstów w interesie publicznym przez podmioty stosujące. Załącznik I zawiera **unijne ikony do oznaczania treści AI**, dostępne dla twórców i wydawców. Stosowanie ikony UE to najmocniejszy dowód należytej staranności przy etykiecie. Kodeks uznano za odpowiedni (opinia Komisji 8.07.2026, następnie Rada ds. AI). **Wytyczne Komisji do art. 50** opublikowano 12.11.2026 (C/2026/6005, także po polsku; niewiążące). (Zmiana 2026-12-12: strona KE https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai podaje publikację wytycznych 20.07.2026; 12.11.2026 to data w Dz.Urz. UE jako C/2026/6005. Ta sama strona: opinia o kodeksie z datą 9.07.2026 — rozbieżność z 8.07.2026 [DO POTWIERDZENIA; zmiana 2026-12-14: rozstrzygnięte — KE zakończyła ocenę 8.07, Rada ds. AI przyjęła ją następnego dnia, 9.07.2026 to data publikacji strony, https://digital-strategy.ec.europa.eu/en/library/commission-opinion-assessment-code-practice-transparency-ai-generated-content, odczyt 2026-12-14]; pierwsza norma zharmonizowana do AI Act w Dz.Urz. 19.10.2026. Odczyt 2026-12-12.)

### [AIA5] Art. 5 — zakazane praktyki (od 2.02.2025; kara do 35 mln EUR lub 7% obrotu)
Dla marketingu istotne:
- **lit. a:** techniki podprogowe albo celowo manipulacyjne lub wprowadzające w błąd, które znacząco ograniczają zdolność do świadomej decyzji i wyrządzają lub mogą wyrządzić poważną szkodę;
- **lit. b:** wykorzystywanie słabości osoby lub grupy ze względu na **wiek, niepełnosprawność albo szczególną sytuację społeczną lub ekonomiczną**, ze znaczącą zmianą zachowania i ryzykiem poważnej szkody (np. personalizowane przez AI komunikaty presji kierowane do seniorów lub osób chorych);
- **lit. ba (Omnibus, od 2.12.2026):** systemy generujące realistyczne obrazy, wideo lub dźwięk przedstawiające intymne części ciała lub czynności seksualne możliwej do zidentyfikowania osoby **bez jej dobrowolnej, konkretnej, świadomej, jednoznacznej i wyraźnej zgody**; lit. bb: materiały przedstawiające wykorzystywanie seksualne dzieci.

### [AIA4] Art. 4 — kompetencje w zakresie AI
Po zmianie Omnibusem (rozporządzenie 2026/1744): dostawcy i podmioty stosujące „podejmują środki, które wspierają rozwój kompetencji w zakresie AI” wśród personelu; obowiązek nie oznacza zapewnienia określonego poziomu kompetencji. Rekomendacja dla klienta: krótkie wewnętrzne zasady używania AI w marketingu.

### [AIA99] Kary (art. 99)
- art. 5: do **35 000 000 EUR** albo **7%** światowego obrotu (wyższa kwota);
- art. 50 i inne obowiązki operatorów (ust. 4 lit. g): do **15 000 000 EUR** albo **3%** obrotu;
- informacje nieprawdziwe dla organów: do 7 500 000 EUR albo 1%.
- Dla MŚP maksimum to **niższa** z dwóch wartości, kwota albo procent obrotu (ust. 6).

### [AIA113] Harmonogram (po Omnibusie)
- 2.02.2025: rozdziały I i II (definicje, art. 4, art. 5);
- 2.08.2025: modele AI ogólnego przeznaczenia, organy, kary;
- **2.08.2026: art. 50 (przejrzystość) i większość rozporządzenia;**
- **2.12.2026: art. 50 ust. 2 dla systemów wprowadzonych przed 2.08.2026; art. 5 ust. 1 lit. ba i bb (materiały intymne, CSAM);**
- 2.12.2027 i 2.08.2028: systemy wysokiego ryzyka (załącznik III i I).

---

## 2. Polska — ustawa z 3.07.2026 o systemach sztucznej inteligencji

[USI] Dz.U. 2026 poz. 1003, https://api.sejm.gov.pl/eli/acts/DU/2026/1003/text.pdf (odczyt 1.12.2026). Status: obowiązujący, wejście w życie 11.08.2026.
- **Organ:** Komisja Rozwoju i Bezpieczeństwa Sztucznej Inteligencji (KRiBSI) — organ nadzoru rynku i pojedynczy punkt kontaktowy (art. 5).
- **Etapy (art. 127):** ustawa weszła w życie po 14 dniach od ogłoszenia; art. 8 do 18 oraz rozdziały 3 do 5, 8 i 9 (m.in. kontrole i postępowanie, kary) — po 3 miesiącach od ogłoszenia (wg opracowań: od **28.10.2026**). (Zmiana 2026-12-14: potwierdzone pierwotnie — ogłoszenie 27.07.2026, w życie 11.08.2026, wskazane przepisy od 28.10.2026, brak aktów zmieniających [PIERWOTNE https://api.sejm.gov.pl/eli/acts/DU/2026/1003, odczyt 2026-12-14].)
- **Kary:** wysokości z art. 99 AI Act, nakłada KRiBSI decyzją; możliwość układu i obniżenia kary; odwołanie do Sądu Okręgowego w Warszawie (sąd ochrony konkurencji i konsumentów, nowy art. 479[88c] KPC).
- Ustawa wykonuje AI Act; materialne obowiązki przejrzystości wynikają bezpośrednio z art. 50 AI Act.

---

## 3. Inne prawo UE i PL, które działa na treści AI niezależnie od AI Act

- **Wprowadzanie w błąd [UPNPR] / [UZNK16]:** obraz AI przedstawiony jako prawdziwe wnętrze, sprzęt, zespół, efekt zabiegu lub produkt to praktyka wprowadzająca w błąd, **nawet z etykietą AI**, jeśli sugeruje, że to stan rzeczywisty (motyw 137 AI Act). Fałszywe opinie lub rekomendacje (także generowane przez AI) to zawsze praktyka nieuczciwa. Ustawa o przeciwdziałaniu nieuczciwym praktykom rynkowym, t.j. Dz.U. 2023 poz. 845 (https://api.sejm.gov.pl/eli/acts/DU/2023/845/text.pdf, odczyt 26.11.2026), art. 7 — praktyki wprowadzające w błąd „w każdych okolicznościach”:
  - pkt 25: „twierdzenie przez przedsiębiorcę, który umożliwia dostęp do opinii konsumentów o produktach, że te opinie zostały zamieszczone przez konsumentów, którzy używali danego produktu lub go nabyli, mimo że przedsiębiorca ten nie podjął uzasadnionych i proporcjonalnych kroków, aby sprawdzić, czy opinie te pochodzą od tych konsumentów”;
  - pkt 26: „zamieszczanie lub zlecanie zamieszczania innej osobie nieprawdziwych opinii lub rekomendacji konsumentów albo zniekształcanie opinii lub rekomendacji konsumentów w celu promowania produktów”;
  - pkt 11: kryptoreklama; pkt 17: nieprawdziwe twierdzenie, że produkt leczy choroby.
  Kara UOKiK do 10% obrotu.
- **Wizerunek i głos:** art. 81 ustawy o prawie autorskim i dobra osobiste (art. 23 i 24 KC) — wygenerowanie realistycznego wizerunku lub głosu **istniejącej osoby** (celebryty, pracownika, pacjenta) wymaga zgody. Podobieństwo do rozpoznawalnej osoby to ryzyko, nawet jeśli nie było intencji.
- **RODO:** wrzucanie do narzędzi AI danych osobowych (zdjęć klientów, danych pacjentów — art. 9 RODO) wymaga podstawy prawnej, umowy powierzenia z dostawcą narzędzia i oceny transferu poza EOG. Wybór dostawcy z przetwarzaniem w UE (np. regiony lub chmury „suwerenne” w UE, takie jak AWS European Sovereign Cloud: spółki w Niemczech, dane i metadane klientów w UE, personel z UE — https://www.aws.eu/governance/, odczyt 1.12.2026) zmniejsza ryzyko transferowe, ale nie zastępuje podstawy prawnej i umowy.
- **Prawo autorskie do wyniku AI:** w prawie polskim i unijnym ochrona wymaga twórczego wkładu człowieka; czysto wygenerowany obraz lub tekst najpewniej nie jest utworem — konkurent może go skopiować, a firma nie ma wyłączności [DO POTWIERDZENIA w orzecznictwie PL]. Ryzyko po stronie wejścia: generowanie „w stylu” konkretnego artysty, z cudzym logo, postacią lub znakiem towarowym.
- **Licencja narzędzia:** sprawdź, czy plan narzędzia pozwala na użycie komercyjne i czy wymaga atrybucji lub zostawienia znaku wodnego.
- **Branże regulowane:** w ochronie zdrowia AI nie zdejmuje obowiązków z `[UDL14]`, `[KEL]`, `[PF55]`, `[UWM55]` (ShellyMed).
- **DSA (akt o usługach cyfrowych):** obowiązki dotyczą głównie platform (przejrzystość reklam, oznaczanie treści komercyjnej przez influencerów przez funkcje platform).

---

## 4. Świat (sprawdzaj, jeśli materiał trafia na dany rynek)

- **USA, federalnie — FTC:** sekcja 5 FTC Act (wprowadzanie w błąd) obejmuje reklamy z AI. **Reguła 16 CFR Part 465** (w mocy od 21.10.2024) zakazuje fałszywych opinii i rekomendacji, w tym wygenerowanych przez AI lub przypisanych nieistniejącym osobom; kara do ok. 53 088 USD za naruszenie [WTÓRNE].
- **USA, Nowy Jork — General Business Law § 396-b (S.8420-A):** od 9.06.2026 reklama zawierająca **„syntetycznego wykonawcę”** (cyfrowo stworzoną postać ludzką) wymaga wyraźnego ujawnienia; kary 1 000 USD, potem 5 000 USD [WTÓRNE].
- **USA, Kalifornia — SB 942 AI Transparency Act (zm. AB 853):** od 2.08.2026 obowiązki dla dużych dostawców narzędzi generatywnych (znaki wodne, narzędzia wykrywania) [WTÓRNE]. Projekty dotyczące wykonawców syntetycznych w reklamie (np. SB 1050) — sprawdzaj.
- **Chiny — Zasady oznaczania treści syntetycznych generowanych przez AI (CAC i inne, od 1.09.2025):** etykieta jawna (widoczna) i ukryta (metadane); platformy sprawdzają metadane [WTÓRNE]. Dotyczy materiałów dystrybuowanych w Chinach.
- **Wielka Brytania:** brak odrębnej ustawy o etykietowaniu; obowiązują zasady reklamy CAP Code (ASA) o wprowadzaniu w błąd także przy AI [DO POTWIERDZENIA].

---

## 5. Platformy (zasady często ostrzejsze niż prawo)

- **Meta:** etykieta „AI info” dla fotorealistycznych treści wygenerowanych lub istotnie zmienionych przez AI (automatycznie z Content Credentials albo po deklaracji); obowiązkowa deklaracja przy reklamach dotyczących spraw społecznych, wyborów i polityki [WTÓRNE]. Reklamy zdrowotne: patrz zasady Health and Wellness i Personal attributes (ShellyMed).
- **TikTok:** reklama w całości lub istotnie wygenerowana przez AI wymaga etykiety AIGC albo własnego wyraźnego oznaczenia; zakaz reklam z AI-wizerunkiem osób publicznych promujących produkty [WTÓRNE].
- **YouTube:** obowiązek ujawnienia realistycznych treści zmienionych lub syntetycznych w YouTube Studio; wyjątki dla treści wyraźnie nierealistycznych, filtrów, drobnych zmian [WTÓRNE].
- **Google Ads:** obowiązkowe ujawnienie treści syntetycznych w reklamach wyborczych [WTÓRNE].

---

## 6. Drzewo decyzji Shelly (dla każdego elementu)

1. Brak AI albo tylko korekta językowa, tłumaczenie z weryfikacją, standardowy retusz (kolor, światło, kadr, usunięcie drobnej skazy) → **AI Act: brak obowiązku** (nie deepfake, tekst zweryfikowany). Sprawdź tylko UPNPR (czy retusz nie zmienia istoty, np. efektu zabiegu).
2. Obraz, dźwięk lub wideo AI, **realistyczne**, przypominające **istniejącą** osobę, przedmiot, miejsce, podmiot lub zdarzenie, możliwe do uznania za prawdziwe → **deepfake [AIA50-4]: etykieta obowiązkowa**, jasna i widoczna przy pierwszym kontakcie (na samej grafice lub wideo; podpis w opisie tylko jako uzupełnienie). Dodatkowo: zgoda osoby `[art. 81]`, ocena UPNPR.
3. Realistyczna fikcyjna **osoba** (np. „pacjentka”, „lekarz”, awatar), którą odbiorca może uznać za prawdziwą → według wytycznych Komisji do art. 50 (C/2026/6005, 12.11.2026) **deepfake: etykieta obowiązkowa**. Ogólna scena bez osób: oceń, czy może uchodzić za prawdziwe miejsce lub zdarzenie. UPNPR: nie wolno sugerować, że to prawdziwy zespół, klient lub miejsce firmy.
4. Ilustracja wyraźnie nierealistyczna (grafika, rysunek, 3D stylizowane) → AI Act: nie deepfake, brak obowiązku.
5. Tekst AI informujący o sprawach interesu publicznego (zdrowie publiczne, bezpieczeństwo, prawo, edukacja obywatelska) → **etykieta, chyba że** udokumentowana weryfikacja człowieka i odpowiedzialność redakcyjna podmiotu. Tekst reklamowy (oferta, promocja) zwykle nie jest „informowaniem o sprawach interesu publicznego”.
6. Chatbot lub asystent na stronie → komunikat „Rozmawiasz z asystentem AI” przy pierwszej interakcji (obowiązek dostawcy, ale firma wdrażająca odpowiada za konfigurację i wobec konsumenta).
7. Wizerunek, głos lub ciało realnej osoby w kontekście intymnym bez wyraźnej zgody → **zakaz [AIA5] lit. ba**, zawsze K. Doprecyzowanie 2026-12-12 (projekt wytycznych KE z 2.12.2026, pkt 59–69, [PIERWOTNE projekt] https://ec.europa.eu/newsroom/dae/redirection/document/135633): zakaz dotyczy realistycznych przedstawień odsłoniętych intymnych części ciała (genitalia, okolica łonowa, odbyt, odsłonięte pośladki, odsłonięte piersi kobiece, sutki, otoczki) lub czynności seksualnych **identyfikowalnej** osoby; częściowe zasłonięcie nie wyłącza zakazu; bielizna lub kostium bez odsłonięcia — poza zakazem (oceń jako W pod kątem wizerunku i RODO); wyjątek medyczny tylko diagnoza i leczenie, nie marketing; zgoda musi dotyczyć konkretnie przeróbki AI (ogólna klauzula nie wystarcza).
8. Personalizowany przez AI przekaz wykorzystujący słabości grupy (wiek, choroba, sytuacja ekonomiczna) z presją → ryzyko [AIA5] lit. b, ocena K lub W zależnie od skali.

**Wzorce etykiet (PL):** „Obraz wygenerowany przez AI”, „Wideo zmodyfikowane przy użyciu AI”, „Głos wygenerowany przez AI”, „Wizualizacja AI, nie zdjęcie gabinetu”, „Tekst przygotowany z pomocą AI” (dobrowolnie). Preferuj ikonę UE z kodeksu praktyk.

---

## 7. Luki, wyjątki i dozwolone możliwości (do sekcji „LUKI I MOŻLIWOŚCI”)

Shelly szuka **zgodnych z prawem** sposobów osiągnięcia celu klienta z mniejszym obciążeniem. Każdą możliwość opisuje z podstawą, warunkami, ryzykiem (niskie, średnie, wysokie) i tym, czego **nie** zmienia. Nigdy nie proponuje ukrywania wymaganej etykiety, usuwania znaków wodnych lub metadanych w celu wprowadzenia w błąd, podszywania się pod realne osoby ani wprowadzania konsumentów w błąd.

1. **Wyjątek redakcyjny dla tekstu [AIA50-4] akapit 2:** tekst AI w interesie publicznym nie wymaga etykiety, jeśli człowiek go zweryfikował lub poddał kontroli redakcyjnej, a firma lub osoba ponosi odpowiedzialność redakcyjną. Warunek praktyczny: zapis, kto i kiedy zatwierdził (np. w `.shelly/raporty/` albo w CMS). W medycynie ta sama weryfikacja przez lekarza spełnia też `[KEL78]`. Ryzyko: niskie przy udokumentowanym procesie.
2. **Tekst reklamowy poza akapitem 2:** tylko reklama bez oświadczeń o zdrowiu, bezpieczeństwie itp. Tekst z oświadczeniami zdrowotnymi traktuj jak informację w interesie publicznym: etykieta albo merytoryczna weryfikacja z odpowiedzialnością redakcyjną (sama korekta nie wystarcza; istotna zmiana przez AI po akceptacji kasuje wyjątek). W medycynie stosuj możliwość 1.
3. **Fikcyjne sceny bez ludzi:** nie dotyczy realistycznych fikcyjnych osób (te są deepfake'iem według wytycznych C/2026/6005). Ogólna scena lub przedmiot, którego nikt nie weźmie za konkretny prawdziwy, może wypaść poza obowiązek. Ryzyko: średnie; przy osobach luki nie ma.
4. **Stylizacja zamiast fotorealizmu:** ilustracja, render 3D wyraźnie nierealny, kolaż graficzny — brak obowiązku etykiety z AI Act, mniejsze ryzyko UPNPR i platform. Ryzyko: niskie.
5. **Wyjątek artystyczny, satyryczny, fikcyjny:** przy wyraźnie twórczym charakterze (np. kampania kreatywna, parodia) wystarczy ujawnienie, które nie psuje odbioru dzieła (np. w napisach końcowych, w opisie, mała ikona). Ryzyko: średnie, jeśli materiał jest jednocześnie reklamą (charakter musi być wyraźnie artystyczny).
6. **Standardowa edycja:** korekta kolorów, światła, kadrowanie, usunięcie drobnych zakłóceń, korekta językowa, tłumaczenie nie tworzą deepfake'u, jeśli nie zmieniają istotnie treści. Ryzyko: niskie, z wyjątkiem retuszu efektów zabiegów, produktów i ciała (UPNPR, platformy).
7. **Okres przejściowy znakowania maszynowego:** obowiązek z ust. 2 ciąży na dostawcach; dla narzędzi z rynku przed 2.08.2026 do 2.12.2026. Zmiana 2026-12-21: **wygasł**, nie jest już możliwością. To nie zwalnia firmy z etykiety deepfake (ust. 4) od 2.08.2026.
8. **Kodeks praktyk:** podpisanie i stosowanie ikon UE to dowód należytej staranności i przewidywalny standard etykiety. Ryzyko: niskie; koszt: proces wewnętrzny.
9. **Zgoda zamiast ryzyka:** wizerunek lub głos pracownika albo ambasadora wygenerowany przez AI jest dopuszczalny przy pisemnej zgodzie obejmującej generowanie AI, zakres i czas (plus etykieta, jeśli deepfake).
10. **Wybór rynku i kanału:** obowiązki NY, Kalifornii, Chin dotyczą materiałów tam kierowanych; kampania kierowana tylko na PL nie musi spełniać prawa NY (ale musi spełniać AI Act i zasady platform globalnie).

Przy każdej luce Shelly dopisuje: „Luka nie zmienia: UPNPR (wprowadzanie w błąd), praw osób trzecich (wizerunek, prawa autorskie), RODO, zasad platform, prawa branżowego.”

---

## 8. Do sprawdzenia przy każdej kontroli

1. Status zatwierdzenia kodeksu praktyk i lista sygnatariuszy; ewentualne wytyczne Komisji do art. 50.
2. Nowe zmiany AI Act po rozporządzeniu 2026/1744.
3. Praktyka KRiBSI (pierwsze decyzje, komunikaty).
4. Zmiany zasad Meta, TikTok, YouTube, Google dotyczących treści AI.
5. Przepisy USA, Chin, UK, jeśli materiał jest tam kierowany.

## Dopisek 2026-12-14 (tygodniowa aktualizacja)
- Klonowanie głosu w reklamie: SO w Warszawie, wyrok z 13.11.2026, XXII GW 724/25 (nieprawomocny) — głos lektora wygenerowany przez AI bez zgody w reklamach na Facebooku naruszył dobra osobiste; przeprosiny, zakaz użycia próbek głosu, 30 tys. zł zadośćuczynienia i ok. 17 tys. zł odszkodowania [WTÓRNE https://czasopismo.legeartis.org/2026/12/wykorzystanie-glosu-wygenerowanego-sztuczna-inteligencja-deepfake-lektor-naruszenie-dobr-osobistych-wyrok/]. Wzmacnia §6 pkt 2 (zgoda obejmująca AI).
- Getty Images v Stability AI, [2026] EWCA Civ 1599 (10.12.2026): wagi modelu nie są „infringing copy” (CDPA) [PIERWOTNE https://caselaw.nationalarchives.gov.uk/ewca/civ/2026/1599]. Dotyczy trenowania w UK.
- Rozporządzenie wykonawcze (UE) 2026/2487 o piaskownicach regulacyjnych AI (Dz.Urz. L 11.11.2026) [PIERWOTNE http://publications.europa.eu/resource/celex/32026R2487].
- UODO (24.11.2026) nie zgadza się z prokuraturą, że przeróbka publicznego zdjęcia nie jest przetwarzaniem danych [PIERWOTNE https://uodo.gov.pl/pl/138/4681]. Konsultacje wytycznych do art. 5 lit. ba/bb nadal do 8.01.2027.

## Dopisek 2026-12-21 (tygodniowa aktualizacja)
- Sklonowany głos, SO w Warszawie, XXII GW 724/25: status zmieniony na [PIERWOTNE sentencja https://bip.warszawa.so.gov.pl/uploads/judgments_src/przetworzone/XXII%20Gw%20724.25%20wyrok.pdf]; 30 000 zł zadośćuczynienia i 17 280 zł odszkodowania (korekta „ok. 17 tys. zł”), usunięcie materiałów także z biblioteki reklam, zakaz wprowadzania próbek głosu do systemów AI. Uzasadnienia brak; nieprawomocność [WTÓRNE].
- Art. 50 ust. 2: okres przejściowy dla systemów sprzed 2.08.2026 minął 2.12.2026 [PIERWOTNE http://publications.europa.eu/resource/celex/32026R1744 ; https://www.gov.pl/web/kribsi/komunikat-w-sprawie-nowych-obowiazkow-dotyczacych-systemow-sztucznej-inteligencji].
- Chatbot: OLG Hamm, 12.05.2026, 4 UKl 3/25: firma odpowiada za nieprawdziwe tytuły podane przez bota [PIERWOTNE komunikat sądu https://www.olg-hamm.nrw.de/behoerde/presse/Pressemitteilungen/zt-Archiv/2026_Pressearchiv/16_26_PE_KI-Chatbot/index.php]. Prawo niemieckie, dopuszczono rewizję; w Polsce argument porównawczy.
- MDCG 2025-6: art. 5 i 50 AI Act stosuje się niezależnie od klasy wyrobu według MDR [PIERWOTNE https://health.ec.europa.eu/document/download/b78a17d7-e3cd-4943-851d-e02a2f22bbb4_en?filename=mdcg_2025-6_en.pdf].
- TSUE C-250/25: opinia RG z 3.11.2026 niewiążąca, wyroku nie znaleziono [PIERWOTNE http://publications.europa.eu/resource/celex/62025CC0250]. BGH I ZR 281/25 (17.12.2026): pytania do TSUE o TDM [PIERWOTNE https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2026/2026255.html].
- Druk 3268 (karalność intymnych deepfake'ów) w toku [PIERWOTNE https://api.sejm.gov.pl/sejm/term10/processes/3268].

## Dopisek 2026-12-28 (tygodniowa aktualizacja)
- Bez zmian w regułach: na sprawdzonych listach KE, KRiBSI, UODO i UOKiK brak nowych wytycznych i decyzji o AI w treściach [PIERWOTNE https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai ; https://www.gov.pl/web/kribsi/aktualnosci]. Konsultacje art. 5 lit. ba i bb do 8.01.2027. Wyroku C-250/25 brak.
- Wspólne wytyczne KE i EROD o AI Act i RODO: planowane na początek 2027 r. [WTÓRNE https://www.mlex.com/mlex/data-privacy-security/articles/2552175].
