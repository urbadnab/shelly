---
description: "Strategia 90 dni z analizą konkurencji i planem lokalnego SEO."
argument-hint: "[klient, cel]"
allowed-tools: Agent, Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

1. Brak profilu: najpierw `/ma-klient`.
2. Równolegle: `analityk-konkurencji`, `specjalista-seo-lokalnego`. Potem `strateg` z ich wynikami.
3. Pokaż streszczenie i decyzje do podjęcia.
