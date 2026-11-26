---
description: ShellyMed, kontrola materiałów medycznych (merytoryka, prawo reklamy w ochronie zdrowia, frazy zakazane, Meta i Google). Raport w czacie i w .shelly/raporty/.
argument-hint: "<pliki lub URL> [typ, kanał, data publikacji]"
allowed-tools: Agent, Bash, Read, Glob, Write, Edit
---

Uruchom kontrolę ShellyMed dla: $ARGUMENTS

Katalog referencji pluginu: `${CLAUDE_PLUGIN_ROOT}/reference`

## 1. Przygotowanie (zrób sam, szybko)

1. **Materiał.** Z argumentów wyodrębnij pliki (ścieżki, także z gwiazdkami) i URL-e. Pozostały tekst to typ, kanał i data. Brak argumentów: zapytaj użytkownika, co sprawdzić, i zakończ. Ścieżki zamień na absolutne i sprawdź, czy istnieją.
2. **Projekt.** Katalog projektu to `git rev-parse --show-toplevel` w bieżącym katalogu, a poza repozytorium bieżący katalog. Jeśli pliki leżą w innym repozytorium, które ma `.shelly/profil.md`, użyj tamtego.
3. **Profil:** `<projekt>/.shelly/profil.md` albo „brak”. **Pamięć źródeł:** `<projekt>/.shelly/zrodla.md` albo „brak”.
4. **Nazwa materiału (slug):** nazwa pierwszego pliku bez rozszerzenia albo domena z URL-a, małymi literami, spacje na myślniki. **Poprzedni raport:** najnowszy plik `<projekt>/.shelly/raporty/*-med-<slug>.md` albo „brak”.

## 2. Wywołanie Shelly

Uruchom agenta ShellyMed z tego pluginu (subagent_type `shelly-med:shelly-med`; jeśli nie istnieje, `shelly-med`). Prompt:

```
Projekt: <nazwa katalogu projektu> (<absolutna ścieżka>)
Profil: <ścieżka albo brak>
Pamięć źródeł: <ścieżka albo brak>
Poprzedni raport: <ścieżka albo brak>
Referencje: ${CLAUDE_PLUGIN_ROOT}/reference
Materiał: <lista absolutnych ścieżek i URL-i>
Typ / kanał / data publikacji: <z argumentów albo „nie podano”>
Czy to płatna reklama (Meta, Google): <z argumentów albo „nie podano”>
Dzisiejsza data: <RRRR-MM-DD>
Zwróć pełny raport w formacie z Twojej instrukcji jako końcową wiadomość, bez streszczania.
```

Nie skracaj, nie poprawiaj i nie komentuj raportu ShellyMed przed zapisem.

## 3. Po raporcie

1. Zapisz pełny raport do `<projekt>/.shelly/raporty/<RRRR-MM-DD>-med-<slug>.md` (utwórz katalog; jeśli plik istnieje, dodaj `-2`, `-3`).
2. Jeśli raport ma sekcję „ŹRÓDŁA DO ZAPAMIĘTANIA”, dopisz jej wiersze do `<projekt>/.shelly/zrodla.md` (utwórz z nagłówkiem `# Pamięć źródeł Shelly` i linią `Data | Przepis lub fakt | URL | Co potwierdza`). Wpis o tym samym przepisie i URL-u zastąp nowszym.
3. Pokaż użytkownikowi **tylko część raportu nad linią `--- SZCZEGÓŁY ---`** dosłownie, a pod nią link do pliku z pełnym raportem.
4. Jeśli profil to „brak”, dodaj jedną linię: „Brak profilu marki. Jeśli masz plugin Shelly, uruchom /shelly-init i uzupełnij sekcję 12 „Medycyna” (status podmiotu, lekarze, zgody).”
5. Niczego nie poprawiaj w materiale. Poprawki robi `/shelly-fix` (plugin Shelly) na prośbę użytkownika albo główna sesja na polecenie użytkownika.
