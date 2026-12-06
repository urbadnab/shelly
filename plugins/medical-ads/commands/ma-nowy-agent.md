---
description: "Dodaje nowego specjalistę do zespołu Medical Ads."
argument-hint: "<rola i kiedy używać>"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

Działaj w repozytorium wtyczki (źródle, nie w pamięci podręcznej; zapytaj o ścieżkę, jeśli jej nie znasz). Utwórz `agents/<nazwa>.md` z `templates/_NOWY-AGENT.md`, dopisz wiersz do `wspolne/zespol.md`, ewentualny plik wiedzy i podbij wersję w `.claude-plugin/plugin.json` i marketplace. Zwaliduj `claude plugin validate`.
