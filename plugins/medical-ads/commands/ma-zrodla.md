---
description: "Pobiera nowe pozycje ze źródeł wiarygodnych (NIL, OIL, urzędy, UE) i ocenia, co zmienia reguły."
argument-hint: "[--poziom A,B] [--id nil-aktualnosci]"
allowed-tools: Agent, Bash, Read, Write, Edit, Glob, Grep, WebSearch, WebFetch
---

Katalog wtyczki (`<root>`): `${CLAUDE_PLUGIN_ROOT}`
Argumenty: $ARGUMENTS

1. Uruchom `python3 <root>/scripts/pobierz_zrodla.py $ARGUMENTS` (bez `--zapisz`: tylko podgląd). Skrypt czyta publiczne strony, sprawdza robots.txt i nie loguje się.
2. Pokaż użytkownikowi nowe pozycje pogrupowane według poziomu wiarygodności (A najważniejsze) i błędy pobierania.
3. Dla pozycji poziomów A i B uruchom agenta `medical-ads:monitor-prawa` z listą pozycji: ma przeczytać źródło pierwotne i ocenić wpływ na reguły (jakie pliki `wiedza/` i frazy), bez edycji plików wiedzy.
4. Zaproponuj aktualizacje wiedzy i zapytaj, czy je wprowadzić. Stan pobierania zapisuje tylko zadanie tygodniowe, więc podgląd można powtarzać.
5. Wyniki i rekomendacje podawaj z poziomem źródła, URL i datą odczytu.
