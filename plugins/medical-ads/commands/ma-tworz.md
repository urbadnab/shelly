---
description: "Tworzy treść (post, reklama, rolka, strona, grafika) i od razu ją sprawdza."
argument-hint: "<co i dla kogo> [format, kanał, data]"
allowed-tools: Agent, Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

Wspólne: projekt klienta to `git rev-parse --show-toplevel` albo bieżący katalog (lub repozytorium plików, jeśli ma profil). Profil: `.medical-ads/klient.md`, a gdy go brak `.shelly/profil.md`. Raporty i wyniki zapisujesz w `.medical-ads/`. Każdemu agentowi (subagent_type `medical-ads:<nazwa>`) przekaż: `<root>`, katalog projektu, profil, materiał (absolutne ścieżki), kanał, datę dzisiejszą i datę publikacji. Subagenci nie widzą tej rozmowy, więc polecenie ma być kompletne.

1. Ustal format i fakty. Brak profilu: zaproponuj `/ma-klient`.
2. Autor: `copywriter` (teksty), `scenarzysta` (wideo), `art-director` (brief graficzny); przy poście z grafiką najpierw copywriter, potem art-director.
3. Kontrola szybka wyniku (prawnik-reklamy, recenzent-medyczny, korektor i warunkowi) jak w `/ma-kontrola`. Uwagi K i W odeślij autorowi do jednej poprawki.
4. Zapisz w `.medical-ads/tresci/<data>-<slug>.md`: gotowy tekst, brief, twierdzenia do akceptacji lekarza, zgody, wynik kontroli. Nic nie publikuj.
