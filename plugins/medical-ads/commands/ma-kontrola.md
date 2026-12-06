---
description: "Pełna lub szybka kontrola materiału przez zespół specjalistów Medical Ads."
argument-hint: "<pliki lub URL> [szybko|pelna] [kanał, data, płatne]"
allowed-tools: Agent, Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

1. Brak materiału: zapytaj. Domyślny tryb: `szybko` dla pojedynczego posta organicznego, `pelna` dla reklam płatnych, stron, druku, rolek i estetyki. Powiedz, który wybrałeś; tryb pełny uruchamia do 10 agentów i zużywa wyraźnie więcej limitów.
2. Przeczytaj `<root>/wspolne/zespol.md` i dobierz agentów kontroli według kolumny „Kiedy uruchamiać” (w trybie szybkim tylko te z „tak” lub spełnionym warunkiem). Uruchom ich **równolegle**, w jednej wiadomości.
3. Tryb pełny: po ich wynikach uruchom `adwokat-diabla` (materiał + wszystkie uwagi), potem `redaktor-naczelny` (uwagi + rozstrzygnięcia + profil + poprzedni raport). Tryb szybki: scal sam według zasad z `<root>/agents/redaktor-naczelny.md`.
4. Zapisz pełny raport w `.medical-ads/raporty/<data>-<slug>.md`, źródła dopisz do `.medical-ads/zrodla.md`. Pokaż tylko część nad `--- SZCZEGÓŁY ---` i link.
5. Niczego w materiale nie zmieniaj.
