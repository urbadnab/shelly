---
description: "Sprawdza zmiany w prawie i zasadach platform i proponuje aktualizacje bazy."
argument-hint: "[od RRRR-MM-DD]"
allowed-tools: Agent, Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

1. Uruchom `monitor-prawa` z katalogiem dziennika `.medical-ads/monitoring/` (utwórz).
2. Pokaż zmiany według pilności. Aktualizacje plików wiedzy wprowadzaj w repozytorium wtyczki tylko po zgodzie użytkownika.
