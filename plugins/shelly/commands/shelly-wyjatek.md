---
description: Zapisuje odrzuconą uwagę Shelly jako wyjątek w profilu projektu, żeby nie wracała.
argument-hint: "<numer uwagi> [decyzja i zakres, np. zostaje, tylko ten plakat]"
allowed-tools: Read, Edit, Write, Bash, Glob, AskUserQuestion
---

Zapisz wyjątek Shelly. Argumenty: $ARGUMENTS

1. **Projekt i profil.** Projekt: `git rev-parse --show-toplevel` albo bieżący katalog. Profil: `<projekt>/.shelly/profil.md`. Brak profilu: powiedz, żeby najpierw uruchomić `/shelly-init`, i zakończ.
2. **Uwaga.** Z najnowszego raportu w `<projekt>/.shelly/raporty/` weź uwagę o podanym numerze (poziom, miejsce, cytat, powód). Kilka numerów: każdy osobno. Brak numeru albo raportu: zapytaj, o co chodzi.
3. **Decyzja i zakres.** Jeśli argumenty ich nie podają, zapytaj jednym pytaniem (AskUserQuestion) o zakres: „tylko ten materiał”, „cała seria lub kampania”, „wszystkie materiały”. Decyzję zapisz własnymi słowami użytkownika, krótko.
4. **Prawo i fakty.** Jeśli uwaga dotyczy prawa albo faktów (obszar Fakty lub Prawo, poziom K lub W), powiedz użytkownikowi jednym zdaniem, jakie ryzyko zostaje, i dopisz do decyzji „Decyzja właściciela, ryzyko świadomie przyjęte”. Bez tej zgody użytkownika takiego wyjątku nie zapisuj.
5. **Zapis.** Dopisz wiersz na końcu tabeli w sekcji „Wyjątki i decyzje właściciela” profilu:
   `| <DD.MM.RRRR> | <materiał>: <skrót uwagi, nr z raportu> | <decyzja> | <zakres>; nie zgłaszać ponownie |`
   Nie zmieniaj innych części profilu.
6. Potwierdź jedną linią, co zapisano.
