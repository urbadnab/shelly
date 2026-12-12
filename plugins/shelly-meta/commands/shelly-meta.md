---
description: "Kontrola reklamy lub kampanii pod zasady Meta (zdrowie, medycyna estetyczna, reprodukcyjne, suplementy, leki) przed uruchomieniem."
argument-hint: "<pliki, tekst lub URL strony> [kategoria, grupa wiekowa, kraj, format]"
allowed-tools: Agent, Bash, Read, Write, Glob
---

Uruchom kontrolę Shelly Meta dla: $ARGUMENTS

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`

1. Z argumentów wyodrębnij pliki, tekst reklamy i URL strony docelowej; resztę potraktuj jako kategorię, wiek, kraje i format. Brak materiału: zapytaj użytkownika, co sprawdzić, i zakończ. Jeśli brak grupy wiekowej, powiedz, że przyjmujesz najostrzejszy wariant.
2. Projekt: `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików). Profil: `.shelly/profil.md` albo `.medical-ads/klient.md`, jeśli istnieją.
3. Uruchom agenta `shelly-meta:shelly-meta` (a jeśli go nie ma, `shelly-meta`) z kompletnym poleceniem: `<root>` = katalog wtyczki, projekt, profil, materiał (absolutne ścieżki lub tekst), kategoria, grupa docelowa, format, data dzisiejsza. Agent nie widzi tej rozmowy.
4. Zapisz raport w `<projekt>/.shelly/raporty/<RRRR-MM-DD>-meta-<slug>.md`. Pokaż tylko część nad `--- SZCZEGÓŁY ---` i link do pliku.
5. Niczego nie zmieniaj w materiale ani w kontach reklamowych. Jeśli prognoza to RYZYKO lub ODRZUCENIE albo kategoria jest regulowana prawnie (zdrowie, estetyka, leki), przypomnij o osobnej kontroli prawnej (`/ma-kontrola` lub ShellyMed).
