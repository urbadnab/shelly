# Generator frazy.tsv dla ShellyMed. Edytuj listę poniżej i uruchom: python3 generuj_frazy.py
# Kolumny:
# id, wzorzec (regex Python, bez rozróżniania wielkości liter), poziom (K/W/D),
# dotyczy (all albo lista: lecz,lekarz,lek,supl,kosm,wyrob,apteka,niemed,meta),
# kategoria, podstawa (identyfikatory z prawo-medyczne.md), zamiennik
R = []
def r(id, wz, poz, dot, kat, podst, zam): R.append((id, wz, poz, dot, kat, podst, zam))

# 1. Obietnice wyleczenia i gwarancje
r("G01", r"\bwylecz\w*", "K", "all", "obietnica wyleczenia", "UPNPR7 pkt 17; PF55; FIC7; KEL73; META", "„leczymy”, „prowadzimy leczenie”, „pomagamy w leczeniu” (bez obietnicy wyniku)")
r("G02", r"\bgwarant\w*", "K", "all", "gwarancja efektu", "PF55 ust. 2 pkt 2; NIL; UPNPR; KEL73", "usuń; opisz, czego realnie można się spodziewać i od czego zależy efekt")
r("G03", r"\bna\s?pewno\b", "K", "all", "pewność efektu", "PF55; NIL; UPNPR", "usuń albo „u większości pacjentów” z podaniem źródła")
r("G04", r"\b100\s?%|\bsto procent", "K", "all", "stuprocentowa skuteczność lub bezpieczeństwo", "PF55; NIL; COS655; UPNPR", "usuń; podaj dane z badań ze źródłem albo opisz bez liczby")
r("G05", r"\bzawsze (działa|pomaga|skutecz)|\bdziała zawsze\b|\bkażdemu pomoże|\bpomaga każdemu", "K", "all", "uniwersalna skuteczność", "PF55; UPNPR; KEL73", "„może pomóc”, „u części pacjentów”")
r("G06", r"\braz na zawsze\b|\bna zawsze\b|\bnigdy więcej\b|\bzapomnisz o\b|\bpozbędziesz się\b|\bpozbądź się\b", "K", "all", "trwałe usunięcie problemu", "PF55; UPNPR7 pkt 17; META", "„zmniejsza”, „łagodzi objawy”, „efekt utrzymuje się zwykle X miesięcy” (ze źródłem)")
r("G07", r"\bcud\w*|\bmagiczn\w*", "K", "all", "cudowne działanie", "UPNPR; PF55; META clickbait", "usuń")
r("G08", r"\bskuteczn\w* w 100|\bskuteczność potwierdzon\w*|\bpełna skuteczność", "K", "all", "deklaracja skuteczności", "PF55; NIL; COS655", "podaj konkretne badanie i jego wynik albo usuń")
r("G09", r"\bbez (ryzyka|powikłań|skutków ubocznych|działań niepożądanych)|\bbezpieczn\w* w 100|\bcałkowicie bezpieczn\w*|\bzero ryzyka", "K", "all", "brak ryzyka", "PF55 ust. 2 pkt 2; MDR7 lit. c; KEL14", "„niskie ryzyko powikłań”, „o możliwych powikłaniach poinformuje lekarz na konsultacji”")
r("G10", r"\bbez bólu\b|\bbezboles\w*|\bnie boli\b", "W", "all", "obietnica braku bólu", "UPNPR; NIL (obietnice)", "„w znieczuleniu miejscowym”, „zwykle dobrze tolerowany”")
r("G11", r"\btrwał\w* efekt\w*|\befekt\w*.{0,25}\bna lata\b|\butrzyma się (latami|na lata)|\btrwale usuwa", "W", "all", "trwałość efektu", "PF55; COS655; NIL", "„efekt utrzymuje się zwykle X do Y miesięcy” (ze źródłem)")
r("G12", r"\bnatychmiast\w*|\bod razu widoczn\w*|\bpo (pierwszym|jednym) zabiegu|\bjuż po \d+ (dni|dniach|tygodni|zabieg)", "W", "all", "szybkość efektu", "NIL; META clickbait; NHC12 (masa ciała)", "„efekt widoczny zwykle po X” z zastrzeżeniem, że zależy od osoby")

# 2. Superlatywy i porównania
r("S01", r"\bnajleps\w*|\bnajlepiej\b", "K", "lecz,lekarz,apteka,lek", "superlatyw", "NIL; UDL14; KEL73; PF94a ust. 1b pkt 2", "usuń; opisz fakt (np. „specjalista ginekolog”)")
r("S01b", r"\bnajleps\w*|\bnajlepiej\b", "W", "supl,kosm,wyrob,niemed", "superlatyw", "UPNPR; UZNK16; COS655", "usuń albo podaj podstawę (ranking, nagroda z nazwą i rokiem)")
r("S02", r"\bnajtańs\w*|\bnajtaniej\b|\bnajniższ\w* cen\w*", "K", "lecz,lekarz,apteka", "cena jako zachęta", "NIL; UDL14", "usuń; cennik bez komentarza")
r("S03", r"\bnajnowocześniejs\w*|\bnajnowsz\w*|\bnajwyższ\w* (jakoś|klas|standard)", "K", "lecz,lekarz", "superlatyw jakości", "NIL (jakość sprzętu i kadry)", "„aparat USG [model]” albo „gabinet wyposażony w …” bez oceny")
r("S03b", r"\bnajnowocześniejs\w*|\bnajwyższ\w* (jakoś|klas)", "W", "supl,kosm,wyrob,apteka,niemed", "superlatyw jakości", "UPNPR; COS655", "usuń albo udokumentuj")
r("S04", r"\bnajszybs\w*|\bnajszybciej\b|\bnajkrótsz\w* (termin|kolejk)|\bbez kolejek\b", "K", "lecz,lekarz", "superlatyw dostępności", "NIL", "„wolne terminy: [konkretna informacja]”")
r("S05", r"\bjedyn\w* (w polsce|w mieście|w regionie|taki|na rynku)|\bjako jedyn\w*|\bpierwsz\w* w polsce|\bnr\.? ?1\b|\bnumer jeden\b|\blider\w*", "W", "all", "wyłączność lub pierwszeństwo", "UPNPR; UZNK16; NIL", "usuń albo podaj sprawdzalne źródło")
r("S06", r"\blep(sz\w*|si)\b|\blepiej niż\b|\bskuteczniejs\w*|\bbezpieczniejs\w*|\bszybciej niż\b|\bw przeciwieństwie do (innych|tradycyjn)", "W", "all", "porównanie (reklama porównawcza)", "PF55 ust. 2 pkt 2 (leki: K); PF94a ust. 1b pkt 2; UZNK16; COS655 pkt 5; KEL73", "usuń porównanie; opisz własne cechy bez odniesienia do innych")
r("S07", r"\brewolucyjn\w*|\bprzełomow\w*|\binnowacyjn\w*|\bunikaln\w*|\bwyjątkow\w*", "W", "all", "przesadny przymiotnik", "NIL; COS655 pkt 4; UPNPR", "opisz konkretnie, na czym polega metoda")
r("S08", r"\bekspert\w*|\bautorytet\w*|\bmistrz\w*", "W", "lecz,lekarz", "ocena kompetencji", "NIL (jakość kadry); KEL73", "tytuł zawodowy i specjalizacja z CRL")

# 3. Zachęty, presja, ceny w podmiocie leczniczym
r("Z01", r"\bpromocj\w*|\brabat\w*|\bzniżk\w*|\bobniżk\w*|-\s?\d+\s?%|\bwyprzedaż\w*|\bblack friday\b", "K", "lecz,lekarz", "promocja cenowa usług medycznych", "NIL (rabaty, raty); UDL14", "usuń; cennik bez akcentu promocyjnego. Przy programach bezpłatnych z NFZ podaj nazwę programu")
r("Z01b", r"\bpromocj\w*|\brabat\w*|\bzniżk\w*|-\s?\d+\s?%", "W", "apteka", "korzyść za zakup", "PF94a ust. 1b pkt 1; PF53 ust. 2 (leki)", "usuń korzyść powiązaną z zakupem")
r("Z02", r"\brat(y|ach|alnie)\b|\b0\s?%\b|\bna raty\b", "K", "lecz,lekarz", "raty jako zachęta", "NIL", "informacja o formach płatności tylko na stronie, bez akcentu")
r("Z03", r"\bgratis\w*|\bdarmow\w*|\bbezpłatn\w*|\bza darmo\b|\bw prezencie\b", "W", "all", "darmowe lub gratis", "UPNPR7 pkt 20; NIL; PF53 ust. 2", "sprawdź, czy rzeczywiście bez opłat; w podmiocie leczniczym usuń jako zachętę, chyba że to bezpłatne świadczenie NFZ lub program profilaktyczny")
r("Z04", r"\bvoucher\w*|\bbon\w* podarunkow\w*|\bkarta podarunkow\w*", "W", "lecz,lekarz", "voucher na świadczenie", "NIL; UDL14", "ocena ryzyka; informacja o możliwości zakupu bez zachęty")
r("Z05", r"\btylko (dziś|dzisiaj|teraz|do)\b|\bostatni\w* (miejsc|termin|szans)|\bliczba miejsc ograniczon\w*|\bpośpiesz|\bnie zwlekaj\b|\bnie czekaj\b|\bzanim będzie za późno", "K", "lecz,lekarz", "presja czasu i lęk", "NIL (zachęta); UDL14; UZNK16 ust. 1 pkt 3; UPNPR7 pkt 7", "„wolne terminy w grudniu: [dni]”")
r("Z05b", r"\btylko (dziś|dzisiaj|teraz)\b|\bostatni\w* (miejsc|szans)|\bpośpiesz|\bnie zwlekaj\b|\bzanim będzie za późno", "W", "supl,kosm,wyrob,apteka,niemed,lek", "presja czasu i lęk", "UPNPR7 pkt 7; UZNK16 ust. 1 pkt 3; NHC art. 3 lit. e", "usuń presję; podaj rzeczywisty termin oferty")
r("Z06", r"\bumów się (już|teraz|dziś)|\bzapisz się (już|teraz|dziś)|\bzarezerwuj (już|teraz)|\bskorzystaj (już|teraz|z oferty)|\bkup (już|teraz)", "W", "lecz,lekarz", "wezwanie nakłaniające", "NIL (zachęta i nakłanianie); UDL14", "„Rejestracja: tel. …, pon. do pt. 8:00 do 20:00”")
r("Z07", r"\bzadbaj o siebie\b|\bzasługuj\w*|\bpodaruj sobie\b|\bspełnij marzenie|\bpoczuj się pewn\w*", "W", "lecz,lekarz", "emocjonalna zachęta", "NIL; UDL14", "rzeczowy opis świadczenia")

# 4. Lęk, autodiagnoza, cechy osobiste (Meta)
r("L01", r"\bczy (masz|cierpisz|zmagasz|męczy|dokucza|wstydzisz)\w*|\bcierpisz na\b|\bzmagasz się z\b|\bmęczy cię\b|\bdokucza ci\b", "K", "meta", "cecha osobista odbiorcy (zdrowie)", "META personal attributes", "„Leczenie [choroby] w poradni …”, „Konsultacje [specjalność]”")
r("L01b", r"\bczy (masz|cierpisz|zmagasz|męczy|dokucza)\w*|\bcierpisz na\b|\bmęczy cię\b", "W", "all", "sugerowanie choroby odbiorcy, autodiagnoza", "PF55 ust. 2 pkt 3; NIL", "informacja o świadczeniu bez zwracania się do objawów odbiorcy")
r("L02", r"\btwoj\w* (skór|twarz|blizn|ciał|zmarszcz|zmarszczek|cellulit|nadwag|kilogram|brzuch|fałd|łysin|cer\w*|trądzik|niedoskonało|problem)", "K", "meta", "cecha osobista lub atak na wygląd", "META personal attributes; META health (niższość wyglądu)", "opis zabiegu: „zabieg redukcji zmarszczek mimicznych”")
r("L03", r"\bwstyd\w*|\bkompleks\w*|\bbrzydk\w*|\bodstrasza\w*|\bniechlujn\w*|\bszpec\w*", "W", "all", "atak na wygląd lub poczucie wartości", "META health; UZNK16 ust. 1 pkt 1 (dobre obyczaje)", "neutralny opis zabiegu i jego celu")
r("L04", r"\bgroźn\w* (chorob|powikłan)|\bśmierteln\w*|\bmoże cię zabić|\bryzykujesz\b|\bzaniedbanie\w* (grozi|może)", "W", "all", "straszenie", "UZNK16 ust. 1 pkt 3; PF55 ust. 2 pkt 3a; NHC art. 3 lit. e; UPNPR7 pkt 12", "fakty epidemiologiczne ze źródłem, bez dramatyzowania")
r("L05", r"\bbez (wizyty u lekarza|recepty|konsultacji|operacji|skalpela)|\bzamiast (operacji|lekarza|leków|leczenia)|\bunikniesz (operacji|zabiegu|leczenia)", "K", "all", "unikanie porady lekarskiej lub zabiegu", "PF55 ust. 2 pkt 1 lit. a; UPNPR7 pkt 17; KEL78", "„metoda małoinwazyjna, kwalifikacja na konsultacji lekarskiej”")

r("L06", r"\bmasz dość\b|\bmasz (problem|kłopot) z\b|\bmasz (już )?dosyć\b", "K", "meta", "cecha osobista odbiorcy", "META personal attributes", "opis świadczenia bez zwracania się do problemu odbiorcy")
r("L06b", r"\bmasz dość\b|\bmasz (problem|kłopot) z\b", "W", "all", "sugerowanie problemu odbiorcy", "NIL; PF55 ust. 2 pkt 3", "opis świadczenia bez zwracania się do problemu odbiorcy")
r("Z08", r"\bprzed i po\b|\bprzed\s*/\s*po\b|\bbefore\s*(and|&|/)\s*after\b", "W", "all", "zdjęcia przed i po", "ZL40; merytoryka.md sekcja 3; META health (18+)", "tylko z pisemną zgodą pacjenta na publikację, bez retuszu, z opisem warunków (liczba zabiegów, czas)")

# 5. Leczenie i zapobieganie chorobom przez żywność, suplementy, kosmetyki
r("C01", r"\blecz\w*|\bterapi\w*|\bkuracj\w*", "K", "supl,kosm,niemed", "działanie lecznicze produktu nieleczniczego", "FIC7 ust. 3; COS20; UPNPR7 pkt 17; ZL58 (niemed)", "suplement: dozwolone oświadczenie z rejestru UE; kosmetyk: „pielęgnuje”, „łagodzi uczucie …”")
r("C02", r"\bzapobiega\w*|\bchroni przed (chorob|rakiem|nowotwor|zawał|infekcj)|\bprofilaktyk\w*|\bprzeciwdziała\w* chorob", "K", "supl,kosm", "zapobieganie chorobom", "FIC7 ust. 3; NHC art. 14", "dozwolone oświadczenie z rejestru UE w dokładnym brzmieniu")
r("C03", r"\bodporność|\bodporności\b|\bwzmacnia (odporn|organizm)|\bna odporność", "W", "supl", "oświadczenie zdrowotne (odporność)", "NHC art. 10 (tylko z wykazu, np. „witamina C pomaga w prawidłowym funkcjonowaniu układu odpornościowego”)", "brzmienie z rejestru UE dla składnika w ilości wymaganej")
r("C04", r"\bdetoks\w*|\boczyszcza (organizm|z toksyn)|\busuwa toksyn\w*|\bodkwasza\w*|\bodtruwa\w*", "K", "supl,kosm,niemed,lecz,lekarz", "pseudonaukowe działanie", "NHC art. 10; COS655; KEL6 (lekarz); UPNPR", "usuń")
r("C05", r"\bspal\w* tłuszcz|\bschudniesz\b|\bschudnij\b|\b(-|minus )?\d+\s?kg\b|\bkilogram\w* w \d+", "K", "supl,niemed,meta", "szybkość lub wielkość utraty masy ciała", "NHC12 lit. b; META health (czas efektu)", "usuń liczby i tempo; ewentualnie dozwolone oświadczenie (np. o glukomannanie z warunkami)")
r("C06", r"\bnaturaln\w* (więc|zatem|czyli) bezpieczn\w*|\bnaturaln\w* i bezpieczn\w*|\bbo naturaln\w*|\b100\s?% naturaln\w*", "K", "lek,supl,kosm", "naturalne = bezpieczne", "PF55 ust. 2 pkt 1 lit. e; NHC art. 3; COS655 pkt 4", "usuń związek naturalności z bezpieczeństwem")
r("C07", r"\bdieta (nie wystarcza|nie dostarcza)|\bz samej diety nie|\bnie dostarczysz z pożywieniem", "K", "supl", "dyskredytowanie diety", "UBZ27 ust. 5; NHC art. 3 lit. d", "„suplement diety uzupełnia dietę; nie zastępuje zróżnicowanej diety”")
r("C08", r"\bprzeciwnowotworow\w*|\bantyrak\w*|\bna raka\b|\bleczy raka|\bcofa (chorob|cukrzyc|nowotw)|\bodwraca (chorob|proces starzenia)", "K", "all", "leczenie chorób ciężkich lub nieuleczalnych", "UPNPR7 pkt 17; META health (lista chorób); FIC7; KEL6", "usuń; przy podmiocie leczniczym opisz świadczenie rzeczowo")
r("C09", r"\bodmładza o \d+|\bcofa czas|\bcofa (zmarszcz|starz)|\bmłodsz\w* o \d+ lat", "W", "kosm,lecz,lekarz,wyrob,meta", "obietnica odmłodzenia", "COS655; NIL; META", "„wygładza”, „poprawia wygląd skóry” (z dowodami)")
r("C10", r"\bregeneruje (komórk|DNA|tkank)|\bodbudowuje (kolagen|chrząstk|tkank)|\bstymuluje (komórki macierzyste|DNA)", "W", "supl,kosm", "działanie fizjologiczne bez dowodów", "COS655 pkt 3 i 4; NHC art. 10", "dowody albo brzmienie z rejestru")

# 6. Autorytet i rekomendacje
r("A01", r"\bpolecan\w* przez (lekarz|dermatolog|dietetyk|farmaceut|specjalist|ekspert)|\brekomendowan\w* przez|\bzalecan\w* przez (lekarz|dermatolog|specjalist)|\blekarze (polecają|zalecają|rekomendują)", "K", "lek,supl,apteka,wyrob", "rekomendacja profesjonalisty", "PF55 ust. 1; NHC12 lit. c; PF94a ust. 1b pkt 4; UWM55 ust. 2 pkt 1", "usuń rekomendację")
r("A02", r"\bbiał\w* fartuch\w*|\bstetoskop\w*", "W", "lek,supl,apteka,wyrob,kosm", "sugerowanie wykształcenia medycznego (obraz)", "PF55 ust. 1; UWM55 ust. 2 pkt 1; PF94a ust. 1b pkt 4", "usuń z grafiki osoby w stroju medycznym")
r("A03", r"\bklinicznie (potwierdzon|udowodnion|przetestowan)\w*|\bnaukowo (potwierdzon|udowodnion)\w*|\bbadania (dowodzą|potwierdzają|pokazują)|\bpotwierdzone badaniami", "W", "all", "powołanie na badania bez źródła", "COS655 pkt 3; PF54 ust. 2; UWM55 ust. 1; KEL78", "podaj źródło (autor, rok, czasopismo) i co dokładnie zbadano albo usuń")
r("A04", r"\bcertyfikowan\w*|\batestowan\w*|\bzatwierdzon\w* przez|\bzarejestrowan\w* w UE|\bdopuszczon\w* przez (UE|unię|ministerstwo|GIS)", "W", "all", "certyfikat lub zatwierdzenie", "UPNPR7 pkt 2 i 4; COS655 pkt 1", "sprawdź dokument; kosmetyk: zakaz sugerowania zatwierdzenia przez organ UE")
r("A05", r"\bdermatologicznie testowan\w*|\bhipoalergiczn\w*|\bdla skóry wrażliwej", "D", "kosm", "oświadczenie kosmetyczne wymagające dowodu", "COS655 pkt 3", "zostaw tylko z dokumentacją badań")
r("A06", r"\b(tysiące|setki|\d[\d\s]*) (zadowolonych|wyleczonych|pacjentów|zabiegów)|\bzaufało nam\b|\bwykonał\w* (już )?(ponad|blisko|przeszło) \d", "W", "lecz,lekarz", "liczby pacjentów jako zachęta", "NIL; UDL14", "usuń albo fakt bez akcentu reklamowego")
r("A07", r"\bopini\w*|\brecenzj\w*|\bco mówią (pacjenci|klienci)|\bzadowolen\w* pacjen", "W", "lecz,lekarz,wyrob,lek", "opinie pacjentów w materiale", "UPNPR7 pkt 25 i 26; ZL40 (tajemnica); UWM58 pkt 3", "tylko autentyczne, ze zgodą, bez danych o zdrowiu umożliwiających identyfikację")

# 7. Leki Rx, wyroby, marki
r("R01", r"\bbotoks\w*|\bbotox\w*|\bdysport\w*|\bazzalure\w*|\bbocouture\w*|\bxeomin\w*", "K", "all", "nazwa handlowa leku Rx (toksyna botulinowa)", "PF57 ust. 1 pkt 1; PF60; META drugs", "„zabieg z użyciem toksyny botulinowej” tylko jako informacja o metodzie, bez zachęty")
r("R02", r"\bozempic\w*|\bwegovy\w*|\bmounjaro\w*|\bsaxend\w*|\bsemaglutyd\w*|\btirzepatyd\w*|\bliraglutyd\w*", "K", "all", "lek Rx na otyłość lub cukrzycę", "PF57 ust. 1 pkt 1; META drugs; GOOGLE", "usuń nazwę leku; „leczenie otyłości w poradni …” (podmiot leczniczy, rzeczowo)")
r("R03", r"\bna recept\w*|\blek\w* recept\w*|\bantybiotyk\w*|\bsteryd\w*|\bhormon\w* wzrostu", "W", "all", "lek Rx w przekazie publicznym", "PF57; PF52 ust. 3 pkt 5", "sprawdź, czy to informacja o zdrowiu bez odniesienia do produktu")
r("R04", r"\bkwas\w* hialuronow\w*|\bwypełniacz\w*|\bstymulator\w* tkankow\w*|\bnici liftingując\w*|\blaser\w*|\bHIFU\b|\bRF mikroigł\w*|\bkriolipoliz\w*|\bendermologi\w*", "W", "all", "usługa z użyciem wyrobu medycznego", "UWM58 ust. 1 pkt 1; UWM55; MDR7", "bez marki wyrobu i bez obietnic; bez wizerunku personelu medycznego, jeśli to reklama usługi wyrobem")
r("R05", r"\bwypełnianie ust\b|\bpowiększanie ust\b|\bmezoterapia igłow\w*|\bwolumetri\w*|\blipoliz\w* iniekcyjn\w*", "W", "niemed", "zabieg medycyny estetycznej poza gabinetem lekarskim", "Komunikat MZ 01.2026; ZL58; PF57; UWM55 ust. 2 pkt 3", "zweryfikuj, czy wykonuje lekarz; jeśli nie, materiał nie może tego oferować")

# 8. Tytuły i kwalifikacje
r("T01", r"\bdr\.?\s+[A-ZŁŚŻŹĆŃÓ]", "W", "lecz,lekarz", "tytuł „dr” wymaga stopnia doktora", "KEL70; UPNPR", "sprawdź w CRL i bazie Nauka Polska; inaczej „lek.” / „lek. dent.”")
r("T02", r"\bspecjalist\w*", "W", "lecz,lekarz,niemed", "tytuł specjalisty", "KEL70; ZL (tytuł specjalisty)", "tylko przy tytule specjalisty w danej dziedzinie; inaczej „lekarz w trakcie specjalizacji z …”")
r("T03", r"\bprof\.|\bprofesor\w*|\bdr hab\.", "W", "all", "tytuł naukowy", "KEL70", "sprawdź w bazie Nauka Polska (OPI)")
r("T04", r"\bmedyczn\w* (gabinet|zabieg|kosmetolog)|\bklinik\w*|\bdoktor\w*", "W", "niemed", "sugerowanie charakteru medycznego przez podmiot niemedyczny", "ZL58; UPNPR; UWM55 ust. 2 pkt 1", "nazwa adekwatna do statusu (gabinet kosmetologiczny)")

# 9. Szczepienia, profilaktyka, programy NFZ
r("N01", r"\bNFZ\b|\bbezpłatn\w* w ramach|\bna fundusz\b|\brefundowan\w*", "D", "lecz,lekarz,apteka", "informacja o finansowaniu publicznym", "UDL14 (fakt); PF57 ust. 1 pkt 3 (refundowane leki)", "sprawdź nazwę programu i warunki (wiek, częstotliwość) na nfz.gov.pl lub pacjent.gov.pl")
r("N02", r"\bszczepi\w*", "D", "all", "szczepienia", "PF57 ust. 2 (wyjątek dla szczepień z komunikatu GIS)", "sprawdź, czy szczepionka jest w komunikacie GIS; podaj zalecenia zgodnie z PSO")


# 10. Reguły z researchu 6.12.2026 (wiedza/01, 02, 04, 05, 08)
r("R06", r"\bvistabel\w*|\bnuceiva\w*|\balluzience\w*|\bizotretyno\w*", "K", "all", "nazwa leku Rx", "PF art. 57; GOOGLE", "usuń nazwę; „konsultacja lekarska” bez nazwy leku")
r("R07", r"\bjuvederm\w*|\brestylane\w*|\bradiesse\w*|\bsculptra\w*|\bstraumann\w*|\bnobel biocare|\bmorpheus ?8|\bultherap\w*|\bfotona\w*", "W", "all", "marka wyrobu medycznego", "UWM art. 55 i 58; rozp. o reklamie wyrobów", "nazwa metody bez marki; reklama wyrobu tylko z ostrzeżeniem i za zgodą podmiotu gospodarczego")
r("E01", r"(kosmetolog|kosmetyczk|linergist)\w*.{0,80}(botoks|toksyn|wypełniacz|hialuron|nici|lipoliz|osocz|mezoterapi\w+ igł)|(botoks|toksyn\w+ botulin|wypełniacz|nici lift|lipoliz)\w*.{0,80}(kosmetolog|kosmetyczk|linergist)", "K", "all", "zabieg lekarski oferowany przez nie-lekarza", "Komunikat MZ 23.01.2026; UZL art. 58", "usuń; zabieg wykonuje lekarz lub lekarz dentysta")
r("E02", r"(specjalist|ekspert)\w*\s+(od |ds\.? |w zakresie |w dziedzinie )?medycyny estetycznej", "K", "all", "nieistniejący tytuł specjalisty", "KEL art. 70 i 73", "„lek. … (specjalizacja), certyfikat umiejętności z medycyny estetyczno-naprawczej” (jeśli posiada)")
r("E03", r"\bPRP\b|osocz\w+ bogatopłytkow\w*|komór\w* macierzyst\w*|terapi\w* komórkow\w*|egzosom\w*", "W", "all", "terapia, której Google nie pozwala promować", "GOOGLE healthcare (terapie komórkowe i niepotwierdzone)", "nie używać w Google Ads ani na stronie docelowej; treść merytoryczna do weryfikacji lekarza")
r("E04", r"wlew\w* witamin\w*|ozonoterapi\w*|kroplówk\w* (na |odmładz|detoks|witamin)\w*", "W", "all", "metoda o wątpliwych dowodach", "KEL art. 6 ust. 2; UPNPR art. 7 pkt 17", "ocena lekarska i źródła; bez obietnic zdrowotnych")
r("Z09", r"\bkonkurs\w*|\brozdanie\b|\bgiveaway\b|\bwygraj\w*", "W", "lecz,lekarz,wyrob,apteka", "konkurs lub rozdanie", "UDL14; regulamin konkursu", "treść edukacyjna zamiast konkursu")
r("Z10", r"(rabat|zniżk\w*|gratis|prezent|voucher|nagrod\w*).{0,50}opini\w*|opini\w*.{0,50}(rabat|zniżk\w*|gratis|prezent|w zamian)", "K", "all", "korzyść za opinię", "UPNPR art. 7 pkt 26; zasady Google i ZnanyLekarz", "„Będziemy wdzięczni za szczerą opinię.” bez korzyści")
r("D01", r"(podczas|na) (pani|pana|twoj\w+) wizy\w+|nie (stawił\w*|przyszł\w*|opłacił\w*) się|nasz\w* pacjent\w* [A-ZŁŚŻŹĆ]\w+", "K", "all", "ujawnienie, że ktoś jest pacjentem", "prawa pacjenta art. 13 i 14; UZL art. 40; RODO art. 9", "neutralna odpowiedź bez potwierdzania wizyty i kontakt prywatny")
r("D02", r"(wypełniając|wysyłając) formularz.{0,80}(zgadzasz|wyrażasz zgodę).{0,80}(marketing|handlow|ofert)|korzystając (z|ze) (strony|serwisu).{0,50}(zgadzasz|akceptujesz)|dalsze (korzystanie|przeglądanie).{0,50}zgod", "K", "all", "zgoda domniemana", "PKE art. 398 do 400; RODO art. 7", "osobna, niezaznaczona zgoda; baner z aktywnym wyborem")
r("D03", r"(wyślij|prześlij|podeślij)\w*.{0,40}(zdjęci|wynik)\w*.{0,40}(whatsapp|messenger|wiadomości prywatnej|\bdm\b|priv)", "W", "all", "dane o zdrowiu przez komunikator", "RODO art. 9 i 32", "bezpieczny kanał placówki")
r("P01", r"e-?recept\w* (online|przez internet)|recept\w* (online|przez internet)", "K", "meta,lecz,lekarz", "recepta online jako przekaz", "GOOGLE; UDL14", "„konsultacja lekarska” bez obietnicy recepty")
r("P02", r"dla nastolat\w*|studniówk\w*|\b13\+|\bdla uczennic", "W", "wyrob,meta,lek", "kierowanie do małoletnich", "UWM art. 55 ust. 2 pkt 2; META 18+", "targetowanie 18+, bez przekazu do małoletnich")

# 12. Reguły z tygodniowej aktualizacji 12.12.2026 (wiedza/02, 06, 10)
r("H01", r"obowiązkow\w* (szczepieni\w* )?(przeciw(ko)? )?(wirusowi )?HPV.{0,30}(od|w) 2027|HPV.{0,30}obowiązkow\w*.{0,20}2027", "W", "all", "nieaktualna zapowiedź obowiązku HPV", "PSO 2027 (Dz. Urz. MZ 2026 poz. 77) nie wprowadza obowiązku; odłożenie wg mp.pl 4.12.2026 [WTÓRNE]; zmiana 2026-12-14: MZ nie wskazuje terminu (odp. na interpelację 20910, 9.12.2026) [PIERWOTNE]", "Szczepienie przeciw HPV jest zalecane w Programie Szczepień Ochronnych na 2027 r.")
r("H02", r"nowotw\w*.{0,60}\b19[34] ?tys", "D", "all", "nieaktualna liczba zachorowań (KRN za 2023)", "KRN, Nowotwory złośliwe w Polsce w 2024 roku (2026)", "W 2024 r. KRN otrzymał informacje o ponad 207 tys. nowych zachorowań (Źródło: KRN, dane za 2024 r.)")
r("U01", r"\beko\b|\bekologiczn\w*|przyjazn\w* (dla )?środowisk\w*|zielon\w* (gabinet|klinik|przychodni)", "D", "all", "ogólne twierdzenie środowiskowe", "UPNPR art. 7 pkt 4a po DU 2026/1353 (od 27.09.2027)", "konkretne, sprawdzalne działanie, np. segregacja odpadów zgodnie z przepisami")
r("U02", r"neutraln\w* (dla )?klimat\w*|zeroemisyjn\w*|CO2[- ]?neutral\w*", "W", "all", "neutralność klimatyczna (kompensacja)", "UPNPR art. 7 pkt 4c po DU 2026/1353 (od 27.09.2027)", "usuń")
r("U03", r"(jako jedyn\w*|wyróżnia nas|gwarantujemy).{0,30}(sterylizacj\w*|certyfikat\w* CE|oznakowani\w* CE|zgodnie z RODO)", "W", "all", "wymóg prawny przedstawiony jako przewaga", "UPNPR art. 7 pkt 10a po DU 2026/1353 (od 27.09.2027); UDL14 (wyróżnik)", "Stosujemy wyroby z oznakowaniem CE, zgodnie z przepisami.")
r("C01", r"(zapisz się u nas|nasza kolejka|bez kolejki|własn\w* kolejk\w*).{0,40}NFZ|NFZ.{0,40}(bez kolejki|nasza kolejka)", "W", "lecz,lekarz", "kolejka NFZ w zakresach centralnej e-rejestracji", "art. 23c ust. 2 ustawy o świadczeniach; DU 2025/1871 i 2026/1143", "Na świadczenia NFZ w zakresie … obowiązuje centralna e-rejestracja.")
r("P01", r"(pielęgniark|położn)\w*.{0,80}(wypełniacz\w*|kwas\w* hialuron\w*|\bnici\b|osocz\w*|peeling\w* chemiczn\w*|laser\w*)", "W", "lecz,niemed,kosm", "zabieg estetyczny przez pielęgniarkę lub położną", "odp. MZ na interpelację 18122 (20.07.2026)", "zabieg wykonuje lekarz lub lekarz dentysta")


# 13. Reguły z tygodniowej aktualizacji 14.12.2026 (wiedza/01, 02, 03, 04, 05, 06, 10)
r("X01", r"(cen\w*|już od|tylko)\s*\d+[\d ,]*\s*zł.{0,60}(ze zgod\w* marketingow\w*|z kartą|przy e-?faktur\w*|w abonamencie|przy umowie na)", "W", "all", "cena po rabacie warunkowym bez ceny bazowej", "UOKiK, decyzja RKR-5/2026 (Netia, 10.12.2026); UPNPR art. 5; UDL14 (rabat w podmiocie leczniczym)", "Cena: X zł. Przy [warunek] cena wynosi Y zł (podaj rodzaj, wysokość i warunek zniżki).")
r("X02", r"(abonament\w*|pakiet\w*|subskrypc\w*).{0,40}(odnawia się automatycznie|automatyczn\w* przedłużen\w*).{0,60}(now\w* cen\w*|aktualn\w* cenni\w*)", "D", "all", "podwyżka przy auto-odnowieniu bez zgody", "UOKiK, interwencja wobec Google (9.12.2026): podwyżka wymaga opt-in", "Przedłużenie po nowej cenie wymaga Twojej wyraźnej zgody.")
r("X03", r"(prawnie )?uzasadnion\w* interes\w*.{0,60}(remarketing\w*|reklam\w* (spersonalizowan|ukierunkowan|behawioraln)\w*|profilowan\w*|śledzeni\w*)", "K", "all", "reklama behawioralna na uzasadnionym interesie", "Sąd UE T-8/24 (9.12.2026); EROD wytyczne 1/2024 v2.0 pkt 114, 119; PKE art. 399", "na podstawie Twojej zgody (art. 6 ust. 1 lit. a RODO, zgoda na cookies)")
r("X04", r"(zgod\w*|przekaz\w*|udostępni\w*).{0,60}(naszym partner\w*|podmiot\w* współpracując\w*|zaufan\w* partner\w*)", "D", "all", "zgoda marketingowa na nienazwanych partnerów", "kodeks UODO; opinia RG w C-317/25 (17.09.2026, niewiążąca)", "wymień partnerów z nazwy; osobna zgoda dla każdego")
r("X05", r"(zarejestrowan|zatwierdzon|dopuszczon|certyfikowan)\w*\s+(w|przez)\s+(URPL|EUDAMED|Urz\w* Rejestracji)", "W", "wyrob,lecz,niemed", "rejestracja w EUDAMED/URPL jako atest", "komunikat Prezesa URPL z 25.05.2026 (rejestracja to obowiązek podmiotu); UPNPR; U03", "Wyrób medyczny z oznakowaniem CE. Producent: [X].")
r("X06", r"suplement\w*.{0,60}(dla dzieci|dla maluch\w*|dla przedszkolak\w*|dla uczni\w*|dla nastolat\w*)", "D", "supl", "reklama suplementu kierowana do dzieci", "kierunek: Kierunki Polityki Lekowej 2027–2032 (MZ, 9.12.2026), nie prawo", "przekaz do dorosłych; targetowanie 18+")
r("X07", r"(sklonowan|wygenerowan|syntetyczn)\w* głos\w*", "W", "all", "głos AI realnej osoby", "SO Warszawa XXII GW 724/25 (13.11.2026, nieprawomocny) [WTÓRNE]; AIA50-4", "nagranie prawdziwego lektora z pisemną zgodą obejmującą AI albo głos syntetyczny nienaśladujący nikogo, oznaczony")
r("X08", r"HPV.{0,60}rocznik\w* 2018|rocznik\w* 2018.{0,60}HPV", "W", "all", "niepotwierdzony zakres obowiązku HPV", "odp. MZ na interpelacje 19944 i 20910 (projekt: 9–15 lat; brak terminu)", "projekt przewiduje obowiązek dla dzieci od 9 do 15 lat; przepisów jeszcze nie przyjęto")
r("X09", r"(test\w*|badani\w*) HPV.{0,40}(wymaga\w*|potrzebn\w*|tylko (ze|z)) skierowani\w*", "W", "all", "test HPV HR w programie rzekomo ze skierowaniem", "NFZ, komunikat 8969 (bez skierowania, 25–64 lata)", "bez skierowania, dla kobiet w wieku 25–64 lata")
r("X10", r"(bezpłatn|darmow)\w* cytologi\w*.{0,30}(NFZ|w programie|program\w*)", "D", "all", "cytologia jako badanie programu NFZ", "DU 2026 poz. 754; odp. MZ na interpelację 20114 (od 1.08.2026 test HPV HR)", "test HPV HR w programie NFZ (cytologia płynna przy wyniku dodatnim)")
r("X11", r"leczeni\w* onkologiczn\w*.{0,40}bez karty", "W", "lecz,lekarz", "leczenie onkologiczne NFZ bez karty DiLO", "NFZ, komunikat 9070 (e-DiLO od 1.01.2027)", "Planowe leczenie nowotworów litych na NFZ wymaga karty DiLO/e-DiLO.")
r("X12", r"(potrzebn|wymagan|konieczn)\w* now\w* skierowani\w*", "D", "lecz,lekarz", "nowe skierowanie przy zmianach NFZ 2027", "NFZ, komunikat 9072 (8.12.2026)", "Dotychczasowe skierowanie jest honorowane, jeśli dotyczy tego samego celu leczenia.")
r("X13", r"Dzie\w* Nerek.{0,20}12\.?0?3|12 marca.{0,30}Nerek", "D", "all", "błędna data Światowego Dnia Nerek 2027", "worldkidneyday.org/2027-campaign", "11 marca 2027")
r("X14", r"\bprzytyj\w*|przybierz\w* na wadze|nabierz\w* masy|\+\s?\d+\s?kg\b", "W", "meta", "przybieranie masy (18+, clickbait)", "META Health and Wellness (weight gain), kopia archiwalna 5.12.2026", "konsultacja dietetyczna dotycząca prawidłowej masy ciała; grupa 18+")
r("X15", r"wystarczy (nosić|założyć)|noś i (chudnij|modeluj)", "K", "meta", "efekt wyłącznie przez noszenie produktu", "META Health and Wellness", "realistyczny opis działania produktu")
r("X16", r"bez (okresu )?rekonwalescencji|bez przestoju|zero downtime|bez żadnego ryzyka", "W", "all", "obietnica braku rekonwalescencji lub ryzyka", "UPNPR; KEL; TikTok cosmetic surgery (USA i Kanada, ujawnienie ryzyka)", "czas powrotu do aktywności omawia lekarz; możliwe działania niepożądane: …")

# 11. Meta: reguły z oficjalnego tekstu (wiedza/09), typ "meta"
r("M01", r"(wylecz|lecz|usun|pozb|zlikwid|wyeliminuj|cofn)\w*.{0,40}(cukrzyc|opryszczk|chorob\w* tarczyc|tarczyc|łuszczyc|ebol|nowotwor|\brak(a|u|iem)?\b|autyzm|alzheimer|parkinson|\bsla\b|stwardnieni\w* zanikow|\bhiv\b)|(cukrzyc|opryszczk|łuszczyc|nowotwor|autyzm|alzheimer|parkinson|\bhiv\b)\w*.{0,30}(do wyleczenia|można wylecz|znika|ustępuje całkowicie)", "K", "meta", "twierdzenie o wyleczeniu choroby z listy Meta", "META Health and Wellness (lista zamknięta; objawy dozwolone)", "„leczenie objawowe”, „wsparcie w prowadzeniu choroby” w poradni; bez obietnicy wyleczenia")
r("M02", r"\bw (ciągu )?(\d+|kilka|kilkanaście|parę) (dni|dniach|tygodni|tygodniach|miesięcy)\b.{0,40}(efekt|schudni|zniknie|zniknął|usuni|poprawi|odmłodz|wylecz)|(efekt|schudni|zniknie|usuni|poprawi|odmłodz|wylecz)\w*.{0,40}\bw (ciągu )?(\d+|kilka|parę) (dni|tygodni|miesięcy)", "W", "meta", "obietnica wyniku w określonym czasie", "META clickbait; przy odchudzaniu wymagany jasny czas (z zastrzeżeniem)", "usuń; albo „efekty są indywidualne, zwykle widoczne po X, według …” z zastrzeżeniem")
r("M03", r"\bszok\w*|nie uwierzysz|lekarze (tego )?nienawidzą|jeden prosty trik|sekret\w* (lekarzy|odchudzania|młodości)|zdumiewając\w*|niewiarygodn\w*", "W", "meta", "clickbait zdrowotny", "META clickbait", "rzeczowy opis usługi")
r("M04", r"\bbrzydk\w*|\bobwisł\w*|\btłust\w*|\bgrub\w*|\bspasion\w*|\bwstydliw\w*|\bśmierdz\w*|\bobrzydliw\w*|nieświeży oddech|\bflaki\b|\bboczki\b|\bfałdy\b", "K", "meta", "stwierdzenie niższości wyglądu", "META Health and Wellness (kosmetyka, odchudzanie)", "neutralny opis zabiegu i jego celu")
r("M05", r"wybiel\w* skór\w*|rozjaśni\w* skór\w*|jaśniejsz\w* karnacj\w*", "K", "meta", "wybielanie skóry", "META Health and Wellness (trwała zmiana koloru)", "usuń; opis pielęgnacji bez zmiany koloru skóry")
r("M06", r"\bdla (osób|ludzi|pacjent\w*|kobiet|mężczyzn|dzieci) (z|ze|cierpiąc\w+ na|chorując\w+ na|mając\w+)\s+\w+", "W", "meta", "nazwanie stanu zdrowia odbiorcy jako powodu reklamy", "META Personal attributes [komentarz WTÓRNY]", "opis usługi: „Poradnia …”, „Konsultacje …”")
r("M07", r"\btw(ój|oja|oje|oich|ojego|ojej|ojemu)\b.{0,30}(ból|bóle|zmęczeni|stres|lęk|depresj|cukrzyc|nadciśnieni|choroba|schorzeni|niepłodn|nadwag|otyłoś|problem\w* z|brzuch|skór|twarz|ciał|ud[ao]|piersi|nos\b|zęby|włos|cer[aąy]|waga|sylwetk|figur)|(czy|jak) (cierpisz|się czujesz|dokucza|boli cię)|(^|[.!?:;\-]\s*|\s)(masz|cierpisz|zmagasz się|boli cię|czujesz)\b[^.!?]{0,40}\?", "K", "meta", "twierdzenie lub sugestia stanu zdrowia odbiorcy", "META Personal attributes", "forma bezosobowa: „Konsultacje …”, „Leczenie …”")
r("M08", r"szczepionk\w*.{0,40}(szkodz|niebezpiecz|trując|nie działa|nie warto|powodują|autyzm)|(nie|przeciw)\w* szczep\w*|antyszczepion\w*", "K", "meta", "zniechęcanie do szczepień", "META Vaccine discouragement; KEL art. 78", "usuń; rzetelna informacja zgodna z PSO")
r("M09", r"(anoreksj|bulimi|zaburzeni\w* odżywiani)\w*.{0,30}(sposób|metod|jak )|głodówk\w*|dieta cud\w*|jedz mniej|nie jedz|odchudzanie za wszelką cenę|post cud\w*", "W", "meta", "zachęta do zaburzeń odżywiania lub restrykcji", "META Suicide, self-injury and eating disorders; PL: dietetyka", "rzetelna edukacja żywieniowa; konsultacja dietetyczna")
r("M10", r"samoocen\w*|nie lubisz (swojego|swoich)|wstydzisz się\b|wstydzić się (swojego|swoich|swojej)|kompleks\w*", "K", "meta", "negatywna samoocena jako narzędzie sprzedaży", "META zasada promowania pozytywnych doświadczeń (negatywna samoocena)", "neutralny opis usługi, bez odniesienia do wyglądu odbiorcy")
r("M11", r"\bprzed i po\b|\bmetamorfoz\w*|\bbefore\s*(and|&)\s*after\b", "W", "meta", "przed i po", "META: dozwolone dla kosmetycznych 18+; prawo PL osobno (UDL art. 14, UWM art. 58, PF art. 57)", "tylko 18+, bez twierdzeń naruszających i po sprawdzeniu prawa PL")
r("M12", r"\b(zdjęcia|obraz|grafika)\b.{0,30}(zbliżeni|tłuszcz|fałd)|ściska\w* (tłuszcz|brzuch|boczki)|pinch", "K", "meta", "zbliżenie ściskanego tłuszczu (odchudzanie)", "META Health and Wellness", "zdjęcia sylwetki bez zbliżeń na ściskanie tłuszczu")
r("M13", r"(wyłącznie|tylko) (dzięki|przez) (noszeni\w*|opask\w*|plaster\w*|naklejk\w*)", "K", "meta", "wynik wyłącznie przez noszenie produktu", "META Health and Wellness", "usuń; opisz realistycznie, co produkt robi")
r("M14", r"\bin vitro\b|\bivf\b|inseminacj\w*|antykoncepcj\w*|aborcj\w*|menopauz\w*|zaburzeni\w* erekcji|przedwczesn\w* wytrysk", "D", "meta", "kategoria reprodukcyjna Meta (tylko 18+, nacisk na zdrowie)", "META Adult products and reproductive health", "ustaw grupę 18+; opis medyczny, bez przyjemności i seksualizacji")

if __name__ == "__main__":
    import os, re
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reference", "medycyna", "frazy.tsv")
    with open(out, "w", encoding="utf-8") as f:
        f.write("id\twzorzec\tpoziom\tdotyczy\tkategoria\tpodstawa\tzamiennik\n")
        for row in R:
            re.compile(row[1], re.I)
            assert "\t" not in "".join(row), row[0]
            f.write("\t".join(row) + "\n")
    print(len(R), "reguł zapisanych do", out)
