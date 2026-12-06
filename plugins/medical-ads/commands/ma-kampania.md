---
description: "Plan kampanii Meta i Google z oceną ryzyka; niczego nie uruchamia."
argument-hint: "<cel> [budżet, platforma]"
allowed-tools: Agent, Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

1. `planer-kampanii`, potem `prawnik-reklamy` i `kontroler-platform` na planie i kreacjach.
2. Pokaż ryzyko płatnej promocji i poproś o decyzję. Nie twórz ani nie włączaj kampanii na kontach reklamowych bez osobnej, wyraźnej prośby użytkownika.
