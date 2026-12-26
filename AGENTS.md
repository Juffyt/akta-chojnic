# Instrukcja dla agenta AI (Claude Code i inne)

Pomagasz przepisywać akta miasta Chojnic ze skanów. Rozmawiaj po polsku.
Czytaj sam, najmocniejszym modelem, jaki jest dostępny. Na próbie w tym repozytorium użyto Claude Opus 5.6.
Małe i szybkie modele przy starym piśmie zmyślają nazwiska: jeśli jesteś takim modelem, powiedz to i nie zaczynaj.

## Praca

1. `git pull --rebase`, potem `python akta.py stan`.
2. Wybierz z osobą jednostkę, której nikt nie zajął. `python akta.py zajmij NR IMIĘ`, potem od razu commit
   i push pliku `zajete.tsv`. Gdy push się nie uda, `git pull --rebase` i sprawdź, czy druga osoba nie była szybsza.
3. `python akta.py wez NR --ile 3` pobiera zdjęcia i wypisuje ścieżki.
4. Przeczytaj [instrukcja.md](instrukcja.md) i odczytaj każdy skan. Zapisz JSON tam, gdzie wskazał program.
5. `python akta.py oddaj NR SKAN --model TWOJA-DOKŁADNA-NAZWA`. Popraw to, co zgłosi.
6. `python akta.py sprawdz`, potem commit tylko plików z `akta/NR/odczyt/` i push. Opis: `NR: skany 004-006`.
7. Pokaż osobie krótko, co odczytałeś i czego nie jesteś pewien.

Każdy skan to osobny plik, więc dwie osoby przy różnych jednostkach nie wchodzą sobie w drogę.
Nie ustawiaj `--sprawdzil`: to pole wpisuje człowiek, który sam porównał tekst ze skanem.

## Nowa jednostka

Strona Szukaj w Archiwach blokuje programy, więc listę skanów bierze się z przeglądarki, po jednej jednostce,
w ludzkim tempie. Nie obchodź blokad i nie rób pętli po wszystkich jednostkach. Kroki są w [README.md](README.md).
Jeżeli przy jednostce jest zastrzeżenie praw, nie dodawaj jej i powiedz o tym osobie.
