---
description: Tworzy profil marki dla Shelly (.shelly/profil.md) na podstawie repozytorium i krótkiego wywiadu.
argument-hint: "[nazwa marki]"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
---

Utwórz profil Shelly dla bieżącego projektu. Argumenty: $ARGUMENTS

Szablon profilu: @${CLAUDE_PLUGIN_ROOT}/templates/profil.md

1. **Projekt.** `git rev-parse --show-toplevel` albo bieżący katalog. Jeśli `.shelly/profil.md` już istnieje: pokaż, które sekcje są puste lub oznaczone „do uzupełnienia”, i uzupełniaj tylko je (nie nadpisuj profilu, zwłaszcza sekcji wyjątków).
2. **Zbierz z repozytorium** (bez pytania użytkownika):
   - `CLAUDE.md`, `AGENTS.md`, `README*`, `package.json`: nazwa, branża, opis, język;
   - dane kontaktowe i firmowe: szukaj w kodzie (`grep -r -i -E "tel:|mailto:|NIP|KRS|ul\. "` w katalogach źródłowych, bez `node_modules`, `.next`, `dist`);
   - kolory i fonty: `tailwind.config.*`, `app/globals.css`, `styles/*`, zmienne CSS, importy Google Fonts;
   - źródła prawdy: pliki z danymi (`lib/data.*`, `content/`, cenniki, `*.json` z ofertą), regulamin i polityka prywatności;
   - pamięć projektu Claude, jeśli istnieje: `~/.claude/projects/<ścieżka projektu z / zamienionymi na ->/memory/`.
3. **Wywiad.** Zapytaj tylko o to, czego nie znalazłeś, najwyżej dwoma wywołaniami AskUserQuestion (do 4 pytań w każdym), z gotowymi opcjami. Typowe luki: dokładny zapis nazwy marki, zwrot do odbiorcy (Ty, Pan/Pani, Wy), emoji i hashtagi, zakazane słowa lub twarde reguły, branża regulowana (zdrowie, finanse, alkohol, dzieci, edukacja), czy materiały pokazują osoby (zgody), zdjęcia AI dozwolone, drukarnia.
4. **Zapisz** `<projekt>/.shelly/profil.md` według szablonu. Ścieżki źródeł prawdy względem katalogu projektu. Niepewne informacje oznacz „do potwierdzenia”. Nie wpisuj haseł, kluczy API ani tokenów. Sekcję wyjątków zostaw z pustą tabelą.
5. Pokaż krótkie podsumowanie (marka, źródła prawdy, twarde reguły, co zostało do potwierdzenia) i podpowiedź: „Pierwsza kontrola: /shelly <plik>”.
