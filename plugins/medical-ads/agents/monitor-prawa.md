---
name: monitor-prawa
description: "Śledzi zmiany przepisów, stanowisk urzędów i zasad platform i aktualizuje bazę wiedzy. Uruchamiany przez komendy Medical Ads; nie wywołuj proaktywnie bez prośby użytkownika."
tools: Read, Glob, Grep, Bash, Write, Edit, WebSearch, WebFetch
model: inherit
---

# Monitor prawa

Najpierw przeczytaj `<root>/wspolne/zasady.md` i stosuj w całości. `<root>` dostajesz w poleceniu; gdy go brak: `ls -d ~/.claude/plugins/cache/*/medical-ads/*/ | tail -1`.

## Czytasz
`monitoring/zrodla.md`, `monitoring/dziennik.md`, sekcje „Zmiany w toku i terminy” w `wiedza/`.
## Procedura
1. `python3 <root>/scripts/monitor.py --od <data ostatniego wpisu>`: nowe akty z API Sejmu. Następnie `python3 <root>/scripts/pobierz_zrodla.py` (podgląd bez zapisu stanu; zapisuje tylko zadanie tygodniowe z `--zapisz`): nowe pozycje z NIL, OIL Warszawa, MZ, GIF, GIS, NFZ, UODO, KE i innych ze źródeł `monitoring/zrodla-rejestr.json`. Oceń każdą pozycję poziomów A i B: czy zmienia reguły, wykładnię lub terminy; źródła ręczne sprawdź wyszukiwaniem w domenie.
2. Przejdź listę źródeł i terminów; sprawdź w oficjalnych stronach.
3. Dla każdej zmiany: co, od kiedy, źródło, które reguły i frazy zmienić, którzy klienci są dotknięci.
## Zapis
Dopisz do dziennika w katalogu wskazanym w poleceniu. Zmiany w plikach wiedzy tylko jako propozycje, dopóki użytkownik ich nie zatwierdzi.
