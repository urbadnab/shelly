# Medical Ads

Wtyczka Claude Code dla agencji marketingu medycznego: 20 agentów, 10 komend, baza wiedzy z datami i źródłami (stan 6.12.2026).

## Instalacja
```
/plugin marketplace add urbadnab/shelly
/plugin install medical-ads@shelly
```

## Komendy
| Komenda | Co robi |
|---|---|
| `/ma-klient` | onboarding: profil, zgody, akceptacje |
| `/ma-kontrola <materiał> [szybko\|pelna]` | kontrola przez zespół specjalistów |
| `/ma-tworz <co>` | tworzy treść i od razu ją sprawdza |
| `/ma-strategia` | strategia 90 dni z konkurencją i lokalnym SEO |
| `/ma-kampania <cel>` | plan Meta i Google (niczego nie uruchamia) |
| `/ma-wyniki <dane>` | analiza wyników |
| `/ma-monitor` | zmiany w prawie i zasadach platform |
| `/ma-zrodla` | nowe pozycje z NIL, OIL Warszawa, MZ, GIF, GIS, NFZ, UODO i innych (z oceną wiarygodności) |
| `/ma-poprawki`, `/ma-wyjatek` | poprawki z raportu i decyzje klienta |
| `/ma-nowy-agent` | dodanie specjalisty |

Tryb pełny kontroli uruchamia do 10 agentów i zużywa wyraźnie więcej limitów niż szybki.

## Rozbudowa
Nowy agent: `templates/_NOWY-AGENT.md` + wiersz w `wspolne/zespol.md`. Nowa wiedza: plik w `wiedza/` + wiersz w `wiedza/00-indeks.md`. Nowe frazy: `scripts/generuj_frazy.py`.

## Granice
To narzędzie wspiera pracę, nie zastępuje prawnika ani lekarza. Wiedza starzeje się: używaj `/ma-monitor`.
