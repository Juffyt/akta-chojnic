# Instrukcja dla agenta AI (Claude Code i inne)

Pomagasz przepisywać akta miasta Chojnic ze skanów. Rozmawiaj po polsku.
Czytaj sam, najmocniejszym modelem, jaki jest dostępny. Na próbie w tym repozytorium użyto Claude Opus 5.6.
Małe i szybkie modele przy starym piśmie zmyślają nazwiska: jeśli jesteś takim modelem, powiedz to i nie zaczynaj.

## Praca

1. `git pull --rebase`, potem `python akta.py stan`.
2. Weź pierwszą wolną jednostkę z [kolejnosc.txt](kolejnosc.txt), nie po numerach: `stan` podpowiada ją w ostatnim wierszu.
   Najpierw dokończ te, które osoba już zajęła. Inną weź tylko wtedy, gdy osoba o nią poprosi. `python akta.py zajmij NR IMIĘ`, potem od razu commit
   i push pliku `zajete.tsv`. Gdy push się nie uda, `git pull --rebase` i sprawdź, czy druga osoba nie była szybsza.
3. `python akta.py wez NR --ile 3` pobiera zdjęcia i wypisuje ścieżki.
4. Przeczytaj [instrukcja.md](instrukcja.md) i odczytaj każdy skan. Zapisz JSON tam, gdzie wskazał program.
5. `python akta.py oddaj NR SKAN --model TWOJA-DOKŁADNA-NAZWA`. Popraw to, co zgłosi.
6. `python akta.py sprawdz`, potem commit tylko plików z `akta/NR/odczyt/` i push. Opis: `NR: skany 004-006`.
7. Pokaż osobie krótko, co odczytałeś i czego nie jesteś pewien.

### Osoba bez prawa zapisu (praca przez fork)

Prawo zapisu sprawdzisz przez `gh repo view Juffyt/akta-chojnic --json viewerPermission` (WRITE lub ADMIN). Bez niego:

1. Raz: `gh repo fork Juffyt/akta-chojnic --clone`. Zakłada to kopię na koncie osoby, więc najpierw zapytaj ją o zgodę.
   W folderze kopii `origin` to fork, a `upstream` to repozytorium główne.
2. Przed pracą: `git fetch upstream`, `git switch -c odczyt-NR upstream/main`, `python akta.py stan` oraz
   `gh pr list -R Juffyt/akta-chojnic`: jednostka z otwartego pull requesta też jest zajęta.
3. Po `zajmij` od razu commit, `git push -u origin odczyt-NR` i pull request do `Juffyt/akta-chojnic`
   z tytułem `NR: zajęta przez IMIĘ`. Dzięki temu inni widzą, że jednostka jest wzięta.
4. Dalej jak wyżej od punktu 3. Kolejne odczyty wysyłaj na tę samą gałąź, a pull request sam się uzupełni.
   Gdy został już przyjęty, zacznij nową gałąź od `upstream/main`.

Każdy skan to osobny plik, więc dwie osoby przy różnych jednostkach nie wchodzą sobie w drogę.
Nie ustawiaj `--sprawdzil`: to pole wpisuje człowiek, który sam porównał tekst ze skanem.

## Co się dzieje w projekcie

Gdy pracujesz z właścicielem repozytorium, przeczytaj najpierw [stan-prac.md](stan-prac.md): co zrobione, co odłożone, jakie są ustalenia.
Po większej pracy popraw ten plik. Repozytorium jest publiczne: bez prywatnych danych.

## Nowa jednostka

Strona Szukaj w Archiwach blokuje programy, więc listę skanów bierze się z przeglądarki, po jednej jednostce,
w ludzkim tempie. Nie obchodź blokad i nie rób pętli po wszystkich jednostkach. Kroki są w [README.md](README.md).
Jeżeli przy jednostce jest zastrzeżenie praw, nie dodawaj jej i powiedz o tym osobie.
