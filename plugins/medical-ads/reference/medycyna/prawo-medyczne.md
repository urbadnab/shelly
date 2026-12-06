# ShellyMed: prawo reklamy w ochronie zdrowia (PL i UE)

Stan bazy: **26.11.2026**. Teksty przepisów odczytane z oficjalnych źródeł w tym dniu (API Sejmu, EUR-Lex, nil.org.pl, transparency.meta.com, support.google.com). Cytaty w cudzysłowie są dosłowne. Przed powołaniem się w raporcie na przepis sprawdź, czy nie zmienił się po dacie stanu bazy (sekcja „Do sprawdzenia przy każdej kontroli”).

Identyfikatory w nawiasach kwadratowych (np. `[UDL14]`) są używane w `frazy.tsv` i w raportach.

---

## 0. Najpierw ustal, kto mówi i o czym

Ten sam tekst bywa dozwolony w jednym reżimie i zakazany w innym. Zanim ocenisz frazę, ustal:

1. **Nadawca:** podmiot wykonujący działalność leczniczą (przychodnia, klinika, szpital, gabinet w RPWDL, także praktyka lekarska) / sam lekarz jako osoba / apteka / producent lub dystrybutor (leku, wyrobu, suplementu, kosmetyku) / gabinet niemedyczny (kosmetologia, dietetyk, trener) / influencer.
2. **Przedmiot:** świadczenie zdrowotne / produkt leczniczy (Rx czy OTC) / wyrób medyczny lub usługa wykonywana wyrobem / suplement lub inna żywność / kosmetyk / usługa niemedyczna.
3. **Kanał:** publiczny (social, www, ulotka, plakat) czy do profesjonalistów.

Jeden materiał może podlegać kilku reżimom jednocześnie (np. post kliniki o zabiegu laserem: `[UDL14]` + `[KEL71]` + `[UWM58]` + Meta).

---

## 1. Podmiot wykonujący działalność leczniczą

### [UDL14] Ustawa o działalności leczniczej, art. 14 ust. 1
Tekst jednolity: Dz.U. 2026 poz. 156. https://api.sejm.gov.pl/eli/acts/DU/2026/156/text.pdf (odczyt 26.11.2026).

> „Podmiot wykonujący działalność leczniczą podaje do wiadomości publicznej informacje o zakresie i rodzajach udzielanych świadczeń zdrowotnych. Treść i forma tych informacji nie mogą mieć cech reklamy.”

- Ustawa nie definiuje „cech reklamy”. W praktyce (NIL, doktryna): informacja ma być **neutralna i rzeczowa**; cechą reklamy jest zachęta do skorzystania ze świadczeń w celu zwiększenia liczby pacjentów i przychodów.
- Liczy się **treść i forma** (także grafika, ton, układ, presja czasu, kolorystyka nawołująca).
- Dotyczy także praktyk zawodowych lekarzy, pielęgniarek, fizjoterapeutów (są podmiotami wykonującymi działalność leczniczą).

**Sankcje:**
- **[KW147a] Kodeks wykroczeń, art. 147a § 2** (t.j. Dz.U. 2026 poz. 1372, odczyt 26.11.2026): „Tej samej karze podlega ten, kto podaje do wiadomości publicznej informacje o zakresie i rodzajach udzielanych świadczeń zdrowotnych […] mające formę i treść reklamy.” Kara: areszt, ograniczenie wolności albo grzywna.
- Kontrola organu rejestrowego (wojewoda, okręgowa rada lekarska), zalecenia pokontrolne (art. 111 i 112 ust. 7 UDL), a przy rażącym naruszeniu warunków lub niewykonaniu zaleceń wykreślenie z rejestru (art. 108 ust. 2 pkt 3 i 4 UDL).
- Czyn nieuczciwej konkurencji `[UZNK16]`, odpowiedzialność zawodowa lekarza `[KEL71]`.

### [NIL] Stanowisko Naczelnej Izby Lekarskiej i uchwała NRL nr 29/11/VI
Źródło: https://nil.org.pl/dla-lekarzy/praktyka-lekarska/4240-informowanie-o-dzialalnosci-leczniczej-a-jej-reklama (odczyt 26.11.2026). Uchwała NRL z 16.12.2011 „w sprawie szczegółowych zasad podawania do publicznej wiadomości informacji o udzielaniu przez lekarzy i lekarzy dentystów świadczeń zdrowotnych” (wydana pod stary KEL; nadal powszechnie przywoływana jako wykładnia, status po KEL 2025 do potwierdzenia).

Według NIL niedopuszczalne w informacji podmiotu leczniczego są w szczególności:
- przymiotniki i przysłówki w stopniu najwyższym: „najlepszy” (sprzęt, specjalista), „najtańszy”, „najnowocześniejszy”, „najkrótsze” (terminy), „najtaniej”, „najszybciej”;
- odniesienia do **ceny jako zachęty**: korzystna wysokość ceny, **rabaty, raty** i podobne;
- odniesienia do **jakości** zasobów osobowych i sprzętu;
- według uchwały NRL: zachęta lub nakłanianie do korzystania ze świadczeń; informacje o metodach, **ich skuteczności i czasie leczenia**, obietnice i potoczne określenia; informacje o jakości sprzętu.

Dopuszczalne (wg NIL): tytuł zawodowy, imię i nazwisko, miejsce, dni i godziny przyjęć, rodzaj praktyki, stopień i tytuł naukowy, specjalizacje, umiejętności, szczególne uprawnienia, telefon; **ceny i sposób płatności na stronie internetowej** (cennik jako informacja, nie jako zachęta).

Praktyczna granica: cennik na stronie jest informacją; „-30% na USG tylko w listopadzie” jest zachętą.

---

## 2. Lekarz i lekarz dentysta (odpowiedzialność zawodowa)

### [KEL] Kodeks Etyki Lekarskiej (uchwała nr 5 Nadzwyczajnego XVI Krajowego Zjazdu Lekarzy z 18.05.2024, obowiązuje od 1.01.2025)
Tekst: https://nil.org.pl/uploaded_files/documents/doc_1716532187_kel-2024.pdf (odczyt 26.11.2026). Dawny art. 63 (zakaz reklamy) nie obowiązuje.

- **[KEL71] Art. 71:** „1. Lekarz tworzy swoją zawodową opinię na podstawie wyników swojej pracy. 2. Lekarz jest uprawniony do posługiwania się informacją o oferowanych usługach z zastrzeżeniem, że taka informacja będzie zgodna z zasadami etyki lekarskiej. 3. Informacja o oferowanych usługach oznacza każdą formę przekazu mającą na celu upowszechnianie wizerunku lekarza lub usług związanych z wykonywaniem zawodu lekarza. 4. Lekarz jest odpowiedzialny za informację o oferowanych usługach opublikowaną przez osoby trzecie w jego imieniu lub na jego rzecz. 5. Niedopuszczalne jest wykorzystywanie autorytetu lekarza do promowania usług niezwiązanych z wykonywaniem zawodu lekarza.”
- **[KEL73] Art. 73:** „Lekarzowi nie wolno narzucać swych usług pacjentom lub pozyskiwać pacjentów w sposób niezgodny z zasadami etyki lekarskiej oraz lojalności wobec kolegów. Lekarzowi nie wolno stosować metod nieuczciwej konkurencji, szczególnie w zakresie nierzetelnego informowania o oferowanych usługach, posiadanych kompetencjach, jak i kosztach leczenia.”
- **[KEL70] Art. 70:** „Praktykę lekarską wolno wykonywać wyłącznie pod własnym nazwiskiem. Lekarzowi wolno używać tylko należnych mu tytułów zawodowych i naukowych.” Stąd: „dr” tylko przy stopniu doktora; „lek.” / „lek. dent.” to tytuł zawodowy; „specjalista X” tylko przy tytule specjalisty. Weryfikacja: Centralny Rejestr Lekarzy (https://nil.org.pl/rejestry/centralny-rejestr-lekarzy).
- **[KEL6] Art. 6 ust. 2:** „Lekarzowi nie wolno posługiwać się metodami niezweryfikowanymi naukowo lub uznanymi przez naukę za szkodliwe bądź bezwartościowe.”
- **[KEL65] Art. 65 ust. 3:** zakaz rekomendowania diagnostyki, leczenia lub podmiotu leczniczego ze względu na własne korzyści.
- **[KEL78] Art. 78 ust. 2 do 4:** zakaz propagowania postaw antyzdrowotnych; wypowiedzi publiczne (także social media) o diagnostyce i terapii muszą opierać się na aktualnej wiedzy medycznej; w internecie te same zasady etyczne co przy pacjencie.
- **[KEL56] Art. 56:** ujawnianie związków z producentami leków i wyrobów (konflikt interesów).

**Wniosek:** lekarz jako osoba ma więcej swobody niż podmiot leczniczy, ale (a) rzetelność, (b) brak obietnic i nieuczciwej konkurencji, (c) aktualna wiedza, (d) odpowiedzialność za agencję i (e) zakaz firmowania produktów spoza zawodu (np. suplementy, kosmetyki, odzież) obowiązują. Post firmowany jednocześnie przez lekarza i klinikę ocenia się także przez `[UDL14]`.

### [ZL40] Tajemnica lekarska i prawa pacjenta
- Ustawa o zawodach lekarza i lekarza dentysty, art. 40 ust. 1 (t.j. Dz.U. 2026 poz. 37): „Lekarz ma obowiązek zachowania w tajemnicy informacji związanych z pacjentem, a uzyskanych w związku z wykonywaniem zawodu.”
- Ustawa o prawach pacjenta, art. 13 i 14 (t.j. Dz.U. 2024 poz. 581): obowiązek tajemnicy wszystkich osób wykonujących zawód medyczny.
- RODO art. 9: dane o zdrowiu to dane szczególnej kategorii.
- **W materiałach:** zdjęcia „przed i po”, opisy przypadków, zrzuty wiadomości od pacjentów, opinie z imieniem: tylko za **wyraźną, udokumentowaną zgodą** pacjenta na publikację (osobną od zgody na zabieg), bez danych umożliwiających identyfikację, jeśli zgoda tego nie obejmuje. Wizerunek: art. 81 ustawy o prawie autorskim.
- **[ZL58] Art. 58** tej ustawy: udzielanie świadczeń bez uprawnień albo wprowadzanie w błąd co do uprawnień (np. kosmetolog podający się za lekarza) to przestępstwo.

---

## 3. Produkty lecznicze (leki)

Prawo farmaceutyczne, t.j. Dz.U. 2026 poz. 612, rozdział 4 (art. 52 do 64). https://api.sejm.gov.pl/eli/acts/DU/2026/612/text.pdf (odczyt 26.11.2026).

- **[PF52] Definicja:** reklamą produktu leczniczego jest „działalność polegająca na informowaniu lub zachęcaniu do stosowania produktu leczniczego, mająca na celu zwiększenie: liczby przepisywanych recept, dostarczania, sprzedaży lub konsumpcji”. Nie jest reklamą m.in. informacja o zdrowiu lub chorobach, „pod warunkiem że nie odnoszą się nawet pośrednio do produktów leczniczych” (art. 52 ust. 3 pkt 5).
- **[PF53] Art. 53:** reklama nie może wprowadzać w błąd, ma prezentować produkt obiektywnie i informować o racjonalnym stosowaniu; zakaz korzyści za zakup; zakaz kierowania do dzieci.
- **[PF55] Art. 55 (reklama publiczna) — najważniejsza lista zakazów:**
  - ust. 1: nie może polegać na prezentowaniu produktu przez osoby znane publicznie, naukowców, osoby z wykształceniem medycznym lub farmaceutycznym **lub sugerujące posiadanie takiego wykształcenia** (biały fartuch, stetoskop) ani na odwoływaniu się do ich zaleceń;
  - ust. 2 pkt 1: nie może sugerować, że (a) można uniknąć porady lekarskiej lub zabiegu chirurgicznego, (b) nawet osoba zdrowa poprawi stan zdrowia, (c) nieprzyjmowanie produktu może pogorszyć stan zdrowia (poza szczepieniami ochronnymi z komunikatu GIS), (d) produkt jest środkiem spożywczym lub kosmetykiem, (e) skuteczność lub bezpieczeństwo wynika z **naturalnego pochodzenia**;
  - ust. 2 pkt 2: nie może zapewniać, że produkt „gwarantuje właściwy skutek, nie towarzyszą mu żadne działania niepożądane lub że skutek jest lepszy lub taki sam, jak w przypadku innej metody leczenia albo leczenia innym produktem leczniczym”;
  - ust. 2 pkt 3, 3a, 4: zakaz opisów prowadzących do błędnej autodiagnozy, treści zatrważających, niepokojących przedstawień zmian chorobowych.
- **[PF56] Art. 56:** zakaz reklamy leków niedopuszczonych do obrotu i treści niezgodnych z ChPL (Charakterystyką Produktu Leczniczego).
- **[PF57] Art. 57 ust. 1:** zakaz reklamy publicznej leków **na receptę (Rx)**, zawierających środki odurzające i psychotropowe, refundowanych (oraz OTC o identycznej nazwie). Wyjątek: szczepienia ochronne z komunikatu GIS. **Toksyna botulinowa i wszystkie leki Rx (np. semaglutyd, tirzepatyd) nie mogą być reklamowane publicznie** — ani nazwą handlową, ani w sposób zachęcający do ich stosowania. Komunikat Prezesa URPL z 14.08.2025: produkty z toksyną botulinową mają status Rx (wg źródeł branżowych, do potwierdzenia na urpl.gov.pl).
- **[PF60] Art. 60:** reklamę prowadzi wyłącznie podmiot odpowiedzialny lub na jego zlecenie. Gabinet ani influencer nie reklamują leku na własną rękę.
- **Nadzór i sankcje:** Główny Inspektor Farmaceutyczny (art. 62: nakaz zaprzestania, publikacja decyzji i sprostowania, rygor natychmiastowej wykonalności); art. 129: grzywna za reklamę przez nieuprawnionego, leków niedopuszczonych i niezgodną z ChPL.

**Praktyka dla gabinetów** (ostrożnie: § 5 uchwały NRL 29/11/VI zakazuje praktykom lekarskim informacji o metodach; status uchwały po KEL 2025 niejasny): dopuszcza się informowanie o **metodzie** zabiegu nazwą rodzajową (np. „zabieg z użyciem toksyny botulinowej” w cenniku lub opisie świadczenia), bez nazw handlowych, bez obietnic efektu, bez zachęt. „Botoks”/„Botox” to nazwa handlowa leku Rx. Źródło praktyki: komentarze branżowe, ryzyko oceniaj jako średnie do wysokiego.

---

## 4. Apteki

### [PF94a] Prawo farmaceutyczne, art. 94a — nowe brzmienie od 3.12.2026 (zniesiono też zakaz dla placówek pozaaptecznych w części o wyrobach medycznych)
Ustawa z 22.10.2026 o zmianie ustawy Prawo farmaceutyczne, Dz.U. 2026 poz. 1518, ogłoszona 18.11.2026, wchodzi w życie po 14 dniach od ogłoszenia (sprawdź dokładną datę). https://api.sejm.gov.pl/eli/acts/DU/2026/1518/text.pdf (odczyt 26.11.2026).

- **Stan poprzedni (do 2.12.2026):** „Zabroniona jest reklama aptek i punktów aptecznych oraz ich działalności. Nie stanowi reklamy informacja o lokalizacji i godzinach pracy apteki lub punktu aptecznego.”
- **Od 3.12.2026 (obowiązuje):** reklama apteki jest dozwolona, ale **nie może** (art. 94a ust. 1b): (1) oferować korzyści za zakup lub skorzystanie z usług; (2) być reklamą porównawczą; (3) być kierowana do osób poniżej 18 lat ani używać ich wizerunku lub głosu; (4) wykorzystywać wizerunku lub głosu osób znanych publicznie, osób z wykształceniem medycznym lub sugerujących takie wykształcenie ani ich zaleceń; (5) wykorzystywać farmaceutów w sposób naruszający zasady zawodu; (6) sugerować, że brak skorzystania z oferty pogorszy stan zdrowia; (7) naruszać art. 16 ust. 1 pkt 1 do 3 UZNK; (8) łączyć się z informacjami niezwiązanymi z działalnością apteki. Wizerunek i głos obejmują także **wygenerowane cyfrowo** (AI).
- **Kara:** do 1 000 000 zł, osobno za każdą aptekę (art. 129b w nowym brzmieniu), nakłada WIF.
- Zakaz reklamy placówek obrotu pozaaptecznego odnoszącej się do leków zostaje (ust. 1a).

---

## 5. Wyroby medyczne (także usługi wykonywane wyrobem)

### [MDR7] Rozporządzenie (UE) 2017/745 (MDR), art. 7
https://eur-lex.europa.eu/legal-content/PL/TXT/HTML/?uri=CELEX:32017R0745 (odczyt 26.11.2026). W reklamie wyrobów zakazane są teksty, nazwy, obrazy i symbole, które mogą wprowadzić w błąd co do zastosowania, bezpieczeństwa i działania przez: (a) przypisanie funkcji i właściwości, których wyrób nie ma; (b) fałszywe wrażenie co do leczenia lub diagnozy; (c) nieinformowanie o prawdopodobnym ryzyku; (d) sugerowanie zastosowań innych niż przewidziane (tzw. off-label).

### [UWM] Ustawa o wyrobach medycznych, t.j. Dz.U. 2024 poz. 1620, rozdział 12 (art. 54 do 61)
https://api.sejm.gov.pl/eli/acts/DU/2024/1620/text.pdf (odczyt 26.11.2026).
- **[UWM55] Art. 55 ust. 1 i 2:** reklama publiczna musi być zrozumiała dla laika (także przywoływane badania); **nie może wykorzystywać wizerunku osób wykonujących zawody medyczne lub podających się za takie osoby ani przedstawiać osób w sposób sugerujący, że wykonują taki zawód**; nie może wzywać dzieci; nie może dotyczyć wyrobów przeznaczonych dla profesjonalistów (np. lasery medyczne, wypełniacze dla lekarzy) — reklama publiczna takich wyrobów jest zakazana.
- **[UWM58] Art. 58 ust. 1 pkt 1:** przepisy o reklamie wyrobów stosuje się również do „reklamy działalności gospodarczej lub zawodowej, w której wykorzystuje się wyrób do świadczenia usług — w zakresie, w jakim dotyczy ona usług świadczonych przy użyciu danego wyrobu”. **Post gabinetu o zabiegu konkretnym laserem, urządzeniem do HIFU, kwasem hialuronowym marki X jest reklamą wyrobu.** Pkt 3: opinie użytkowników, którzy dostają korzyść, też są reklamą.
- **[UWM60] Art. 60 ust. 3:** reklama zawiera co najmniej nazwę wyrobu i przewidziane zastosowanie.
- **Kary [UWM103]:** art. 103 ust. 2: reklama sprzeczna z art. 7 MDR lub art. 54 do 60: **do 2 000 000 zł**; art. 103 ust. 1: teksty wprowadzające w błąd co do zastosowania, bezpieczeństwa i działania: do 5 000 000 zł. Nadzór: Prezes URPL.

---

## 6. Suplementy diety i inna żywność

- **[UBZ27] Ustawa o bezpieczeństwie żywności i żywienia, art. 27 ust. 5** (t.j. Dz.U. 2026 poz. 1399): oznakowanie, prezentacja i reklama suplementów „nie mogą zawierać informacji stwierdzających lub sugerujących, że zbilansowana i zróżnicowana dieta nie może dostarczyć wystarczających dla organizmu ilości składników odżywczych”.
- **[FIC7] Rozporządzenie (UE) 1169/2011, art. 7 ust. 3 i 4** (odczyt 26.11.2026): informacje o żywności (także reklama) „nie mogą przypisywać jakiemukolwiek środkowi spożywczemu właściwości zapobiegania chorobom lub leczenia chorób ludzi bądź też odwoływać się do takich właściwości”. **Suplement nie leczy, nie zapobiega chorobom, nie łagodzi objawów choroby.**
- **[NHC] Rozporządzenie (WE) 1924/2006** (tekst skonsolidowany, odczyt 26.11.2026):
  - art. 3: oświadczenia nie mogą być nieprawdziwe, niejednoznaczne, zachęcać do nadmiernego spożycia, sugerować, że zróżnicowana dieta nie wystarcza, ani „odnosić się do zmian w funkcjonowaniu organizmu w sposób wzbudzający lub wykorzystujący lęk”;
  - art. 10 ust. 1: **dozwolone są wyłącznie oświadczenia zdrowotne z unijnego wykazu** (rozporządzenie 432/2012 i rejestr EU Register of nutrition and health claims), w brzmieniu i warunkach z wykazu; ust. 3: ogólne „wspiera odporność”, „dla zdrowia” tylko razem z konkretnym dozwolonym oświadczeniem;
  - **[NHC12] art. 12** — niedozwolone są oświadczenia: (a) sugerujące, że niespożycie żywności może wpłynąć na zdrowie; (b) **odwołujące się do szybkości lub wielkości obniżenia masy ciała**; (c) **odwołujące się do zaleceń poszczególnych lekarzy lub specjalistów** w zakresie zdrowia (np. „polecany przez dietetyków”, „rekomendowany przez lekarzy”);
  - art. 14: oświadczenia o zmniejszaniu ryzyka choroby i o rozwoju dzieci tylko po zezwoleniu, z dopiskiem o wielu czynnikach ryzyka.
- Weryfikacja oświadczenia: rejestr UE https://ec.europa.eu/food/food-feed-portal/screen/health-claims/eu-register (sprawdź dokładne brzmienie i warunki stosowania). Oświadczenia „botaniczne” „on hold” nie są zatwierdzone; oceniaj jako ryzyko.
- **[UBZ25] Art. 25:** preparaty do początkowego żywienia niemowląt: reklama tylko w publikacjach naukowych i specjalistycznych, nie może sugerować równoważności z karmieniem piersią; zakaz promocji w sklepach.
- Nadzór: Państwowa Inspekcja Sanitarna (GIS), UOKiK.
- **Projekt „lex szarlatan”** (nowelizacja ustawy o prawach pacjenta, kary do 1 mln zł, rejestr dezinformacji medycznej): uchwalony przez Sejm 3.07.2026, **skierowany przez Prezydenta do TK 20.08.2026, nie obowiązuje** (stan 26.11.2026, wg mediów: tvn24.pl, rynekzdrowia.pl). Sprawdzaj status.

---

## 7. Kosmetyki

- **[COS20] Rozporządzenie (WE) 1223/2009, art. 20 ust. 1:** w etykietowaniu i reklamie tekst, nazwy, znaki, obrazy „nie są używane tak, aby przypisywać tym produktom cechy lub funkcje, których nie posiadają”.
- **Definicja (art. 2 ust. 1 lit. a):** kosmetyk ma służyć utrzymaniu w czystości, perfumowaniu, zmianie wyglądu, ochronie, utrzymaniu w dobrej kondycji, korygowaniu zapachu. **Kosmetyk nie leczy** (trądziku, łuszczycy, AZS, łysienia jako choroby). Deklaracja działania leczniczego = produkt z pogranicza, ryzyko uznania za lek niedopuszczony.
- **[COS655] Rozporządzenie (UE) 655/2013, wspólne kryteria** (odczyt 26.11.2026): zgodność z przepisami (zakaz sugerowania „zatwierdzenia przez organ UE”; zakaz chwalenia się spełnieniem minimum prawnego, np. „bez parabenów” gdy to standard, „hipoalergiczny” bez dowodów), prawdziwość, **dowody** dla każdego oświadczenia, zgodność ze stanem faktycznym (działanie nie wykracza poza dowody), uczciwość (bez dyskredytowania legalnych składników, np. „bez szkodliwych parabenów”), świadome podejmowanie decyzji. Hiperbole oczywiste dla odbiorcy nie wymagają dowodów.

---

## 8. Ochrona konsumenta i uczciwa konkurencja (dotyczy wszystkich)

- **[UPNPR7] Ustawa o przeciwdziałaniu nieuczciwym praktykom rynkowym, art. 7** (t.j. Dz.U. 2023 poz. 845, odczyt 26.11.2026) — praktyki zawsze nieuczciwe, m.in.:
  - **pkt 17: „twierdzenie, że produkt jest w stanie leczyć choroby, zaburzenia lub wady rozwojowe, jeżeli jest to niezgodne z prawdą”;**
  - pkt 7: fałszywe „tylko przez bardzo ograniczony czas” dla wymuszenia natychmiastowej decyzji;
  - pkt 2 i 4: certyfikat, znak jakości, zatwierdzenie przez organ bez uprawnienia;
  - pkt 11: kryptoreklama (płatna treść udająca publicystykę);
  - pkt 12: nierzetelne informacje o ryzyku dla bezpieczeństwa konsumenta lub rodziny, jeśli nie kupi produktu;
  - pkt 20: „gratis”, „darmowy”, „bezpłatny”, gdy konsument musi zapłacić;
  - pkt 25 i 26: opinie konsumentów bez weryfikacji, **fałszywe lub kupione opinie i rekomendacje** (UOKiK karał firmy handlujące opiniami m.in. w serwisie ZnanyLekarz; zakazane jest też zamawianie takich opinii).
- **[UZNK16] Ustawa o zwalczaniu nieuczciwej konkurencji, art. 16 ust. 1** (t.j. Dz.U. 2026 poz. 85): reklama sprzeczna z prawem lub dobrymi obyczajami; wprowadzająca w błąd; **„odwołująca się do uczuć klientów przez wywoływanie lęku”**; wypowiedź zachęcająca, która „sprawia wrażenie neutralnej informacji” (artykuł sponsorowany bez oznaczenia).
- **[UPP59] Ustawa o prawach pacjenta, art. 59:** praktyki naruszające zbiorowe prawa pacjentów (Rzecznik Praw Pacjenta, decyzja, kara do 500 000 zł za niewykonanie, art. 68).
- **Ceny:** obniżki cen podlegają ustawie o informowaniu o cenach (najniższa cena z 30 dni) — ale w podmiocie leczniczym sama promocja cenowa jest już problemem `[UDL14]`.
- Kary UOKiK za naruszenie zbiorowych interesów konsumentów: do 10% obrotu.

---

## 9. Medycyna estetyczna i kosmetologia

- **Komunikat Ministra Zdrowia z 23.01.2026:** zabiegi medycyny estetyczno-naprawczej (lista procedur a do l, 12 pozycji przygotowana przez KRAUM, m.in. iniekcje toksyny botulinowej i wypełniaczy) to **świadczenia zdrowotne wykonywane wyłącznie przez lekarzy i lekarzy dentystów**. Komunikat nie jest przepisem prawa, ale jest wykładnią organu. Wyłączone m.in. mezoterapia mikroigłowa i zabiegi na urządzeniach dopuszczonych dla nie-lekarzy.
- Skutki dla materiałów: gabinet kosmetologiczny reklamujący „botoks”, „wypełnianie ust kwasem” itp. to (a) reklama leku Rx `[PF57]`, (b) reklama wyrobu dla profesjonalistów `[UWM55]`, (c) ryzyko `[ZL58]` (udzielanie świadczeń bez uprawnień) i wprowadzenia w błąd `[UPNPR]`.
- Gabinet lekarski: informacja o zabiegu nazwą rodzajową, bez marek leków i wyrobów, bez obietnic efektu, zdjęcia „przed i po” tylko ze zgodą, bez retuszu, z realnym opisem (czas, liczba zabiegów, że efekt zależy od osoby).

---

## 10. Inne zawody i podmioty (stan wiedzy, sprawdzaj)

- **Lekarze dentyści:** KEL jak wyżej (dotyczy obu zawodów) + `[UDL14]`.
- **Fizjoterapeuci:** ustawa o zawodzie fizjoterapeuty (t.j. Dz.U. 2026 poz. 584) nie zawiera przepisów o reklamie; obowiązuje Kodeks Etyki Zawodowej Fizjoterapeuty (KIF) — treść do sprawdzenia na kif.info.pl; praktyka fizjoterapeutyczna jako podmiot leczniczy podlega `[UDL14]`.
- **Pielęgniarki i położne:** Kodeks etyki zawodowej pielęgniarki i położnej (NIPiP) + `[UDL14]` przy praktykach.
- **Diagnostyka laboratoryjna:** ustawa o medycynie laboratoryjnej (2022) + `[UDL14]` dla laboratoriów w rejestrze.
- **Psycholodzy:** ustawa z 23.01.2026 o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187) — wg komentarzy wchodzi w życie po 2 latach i 3 miesiącach od ogłoszenia; kodeks etyki przygotuje samorząd. Do tego czasu: `[UPNPR]`, `[UZNK16]`, rzetelność, a przy poradni w RPWDL `[UDL14]`. Tytuł „psycholog” po wejściu ustawy będzie chroniony.
- **Dietetycy, trenerzy, coachowie, terapeuci niemedyczni:** brak ustawy zawodowej; nie mogą sugerować leczenia chorób `[UPNPR7]` pkt 17, `[ZL58]`; nie mogą używać tytułów sugerujących zawód medyczny.

---

## 11. Platformy reklamowe

### [META] Meta (Facebook, Instagram)
- **Health and Wellness** (https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/, zmiana 23.07.2026, odczyt 26.11.2026):
  - reklamy produktów i usług dietetycznych, zdrowotnych, odchudzających, **kosmetycznych zabiegów i operacji** muszą być kierowane do **18+**;
  - zakaz: stwierdzeń o niższości wyglądu („negative and attack an individual's appearance, specific body parts or hygiene”); przy odchudzaniu: zbliżeń na ściskany tłuszcz, obietnic efektu samym noszeniem produktu;
  - zakaz twierdzeń (także od profesjonalistów) o **wyleczeniu chorób nieuleczalnych** z zamkniętej listy: cukrzyca, opryszczka, tarczyca, łuszczyca, ebola, nowotwór, autyzm, alzheimer, parkinson, SLA/MND, HIV (dozwolone: łagodzenie objawów, leczenie objawowe);
  - zakaz clickbaitu: sensacyjny język, przesadne twierdzenia, **obietnica konkretnego efektu w określonym czasie bez zastrzeżeń**;
  - 18+: dozwolone zdjęcia „przed i po” zabiegów kosmetycznych; przy produktach odchudzających trzeba jasno podać czas potrzebny na widoczny efekt.
- **Personal attributes** (https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/, odczyt 26.11.2026): reklama nie może twierdzić ani sugerować cech osobistych odbiorcy, w tym **zdrowia fizycznego lub psychicznego**. Przykłady Meta: ✅ „New diabetes treatment available”, ✅ „Depression counselling”; ❌ „Do you have diabetes?”, ❌ „Depression getting you down? Get help now.”, ❌ „Ready to upgrade your skin to look younger?”. Po polsku: ❌ „Masz cukrzycę?”, „Cierpisz na migreny?”, „Twoje zmarszczki…”, „Wstydzisz się swojego uśmiechu?”; ✅ „Konsultacje diabetologiczne”, „Leczenie migreny w poradni neurologicznej”.
- **Drugs and pharmaceuticals:** reklamy leków Rx tylko w USA, Kanadzie i Nowej Zelandii (LegitScript) — **w Polsce Meta nie dopuszcza reklam leków Rx**; leki OTC: zgodnie z prawem lokalnym i 18+.

### [GOOGLE] Google Ads (https://support.google.com/adspolicy/answer/176031?hl=pl, odczyt 26.11.2026)
- zakaz reklamy **terapii o niepotwierdzonej skuteczności i eksperymentalnych**, terapii komórkowych i genowych;
- **Polska: apteki internetowe — niedozwolone**;
- nazwy leków Rx w reklamach, na stronach docelowych i w słowach kluczowych podlegają ograniczeniom i certyfikacji.

---

## 12. Do sprawdzenia przy każdej kontroli (zmienne)

1. Status „lex szarlatan” (TK, podpis, wejście w życie).
2. Data wejścia w życie i praktyka stosowania nowego art. 94a Prawa farmaceutycznego (reklama aptek).
3. Nowe uchwały NRL i stanowiska Prezydium NRL o informacji o usługach (po KEL 2025).
4. Komunikaty MZ, GIF, GIS, URPL dotyczące medycyny estetycznej, toksyny botulinowej, leków na odchudzanie.
5. Zmiany zasad Meta Health and Wellness (ostatnia: 23.07.2026) i Google Healthcare.
6. Nowe teksty jednolite ustaw (sprawdź `https://api.sejm.gov.pl/eli/acts/search?title=jednolitego tekstu ustawy o …`).

Nowe ustalenia zapisuj w raporcie w sekcji „ŹRÓDŁA DO ZAPAMIĘTANIA”.
