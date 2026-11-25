---
description: Wprowadza poprawki z ostatniego raportu Shelly (wszystkie K i W albo wskazane numery).
argument-hint: "[numery uwag, np. 1 2 5 | wszystko] [ścieżka raportu]"
allowed-tools: Read, Edit, Write, Bash, Glob, Grep
---

Wprowadź poprawki z raportu Shelly. Argumenty: $ARGUMENTS

1. **Raport.** Jeśli podano ścieżkę raportu, użyj jej. W przeciwnym razie weź najnowszy plik z `<projekt>/.shelly/raporty/` (projekt: `git rev-parse --show-toplevel` albo bieżący katalog). Brak raportu: powiedz, żeby najpierw uruchomić `/shelly`, i zakończ.
2. **Zakres.** Numery z argumentów. Bez numerów: wszystkie uwagi K i W. „wszystko”: K, W i D. Sugestii (S) nie wdrażasz bez wskazania ich numerów.
3. **Pliki do zmiany.** Dla każdej uwagi znajdź plik źródłowy z jej miejsca:
   - tekst, Markdown, HTML, JSX/TSX, CSS, dane w kodzie: edytuj bezpośrednio, zastępując dokładnie fragment z cytatu tekstem z poprawki;
   - PDF, PNG, JPG, wideo: szukaj źródła obok lub w projekcie (HTML, `.dc.html`, `.md`, skrypt generujący). Jest źródło: popraw je i, jeśli projekt ma polecenie lub skrypt do ponownego generowania, uruchom go. Brak źródła: nie edytuj binarnego pliku, tylko wypisz poprawkę jako „do ręcznej zmiany” (np. w Canvie);
   - jeśli cytat nie występuje w pliku albo poprawka wymaga decyzji (fakt [DO POTWIERDZENIA], wybór wariantu, zgoda, dane, których nie ma w źródłach), nie zgaduj: pomiń i zapisz jako „wymaga decyzji”.
4. **Nie ruszaj** niczego poza wskazanymi fragmentami. Nie zmieniaj profilu ani raportu.
5. **Podsumowanie** dla użytkownika: lista „nr: plik, zmiana” dla wdrożonych, osobno „do ręcznej zmiany” i „wymaga decyzji”. Na końcu: „Sprawdź ponownie: /shelly <pliki>”.
