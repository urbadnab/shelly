---
description: "Wprowadza poprawki z ostatniego raportu."
argument-hint: "[numery | wszystko]"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

Najnowszy raport z `.medical-ads/raporty/`. Bez numerów: K i W. Edytuj tylko pliki źródłowe tekstowe lub kod; pliki binarne bez źródła i decyzje (fakty, zgody, warianty) wypisz jako „do zrobienia ręcznie”. Na końcu zaproponuj ponowną kontrolę.
