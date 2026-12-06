---
description: "Onboarding klienta: profil, zgody, akceptacje."
argument-hint: "[nazwa klienta]"
allowed-tools: Agent, Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

1. Zbierz, co się da, z repozytorium i istniejącego `.shelly/profil.md`.
2. Zapytaj o braki (AskUserQuestion, najwyżej dwa wywołania).
3. `opiekun-klienta` uzupełnia `.medical-ads/klient.md` na wzorze `<root>/templates/klient.md` i listę braków.
