---
description: "Zapisuje odrzuconą uwagę jako wyjątek klienta."
argument-hint: "<numer> [decyzja i zakres]"
allowed-tools: Read, Write, Edit, Glob, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

Z najnowszego raportu weź uwagę, dopytaj o zakres, przy prawie lub fakcie powiedz o ryzyku i zapisz „ryzyko świadomie przyjęte” tylko za zgodą. Dopisz wiersz do sekcji wyjątków profilu: `| data | uwaga | decyzja | zakres |`.
