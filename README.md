# Akta miasta Chojnic – od skanu do tekstu

Wspólne przepisywanie zespołu [Akta miasta Chojnic](https://www.szukajwarchiwach.gov.pl/zespol/-/zespol/146382)
(sygn. 6/1675/0, Archiwum Państwowe w Bydgoszczy) na tekst, który da się przeszukiwać.
Zespół ma 349 jednostek. Skany w internecie ma 98 z nich, razem 11 944 skany.

## Start (raz na komputerze)

Potrzebne: [Git](https://git-scm.com), [Python](https://www.python.org) 3.9 lub nowszy i Claude Code.

```
git clone https://github.com/Juffyt/akta-chojnic.git
cd akta-chojnic
pip install -r requirements.txt
```

## Kto może pomagać

Każdy, bez pytania o dostęp. Potrzebne jest konto na GitHubie i [GitHub CLI](https://cli.github.com) (`gh auth login`).
Zamiast `git clone` użyj:

```
gh repo fork Juffyt/akta-chojnic --clone
```

Powstanie Twoja kopia (fork). Odczyty trafiają do niej, a stamtąd jako propozycja zmian (pull request) tutaj.
Claude zrobi to za Ciebie według [AGENTS.md](AGENTS.md). Zmiany przyjmuje właściciel repozytorium.
Stali współpracownicy z prawem zapisu wysyłają odczyty bezpośrednio.

## Codzienna praca

Otwórz folder w Claude Code i napisz na przykład:

> Przeczytaj 3 kolejne skany z jednostki 32a, jestem Kuba.

Claude ma całą instrukcję w [AGENTS.md](AGENTS.md): zajmie jednostkę, pobierze zdjęcia, przeczyta, sprawdzi i wyśle.

| Polecenie | Co robi |
|---|---|
| `python akta.py stan` | postęp i kto co czyta |
| `python akta.py zajmij 32a Kuba` | rezerwacja jednostki |
| `python akta.py wez 32a --ile 3` | pobranie kolejnych skanów |
| `python akta.py oddaj 32a 4 --model ...` | kontrola i zapis odczytu |
| `python akta.py szukaj Tietz` | szukanie w odczytach |
| `python akta.py buduj` | teksty do czytania i `osoby.tsv` (Excel) w folderze `wynik` |

## Dodanie jednostki

Gotowe do czytania są jednostki, które `python akta.py stan` tak oznacza. Kolejną dodaje się raz:

1. W [jednostki.tsv](jednostki.tsv) znajdź numer jednostki (pierwsza kolumna, np. `30988065`).
2. Otwórz w przeglądarce, wstawiając ten numer w obu miejscach:
   `https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/NUMER?_Jednostka_resetCur=false&_Jednostka_delta=200&_Jednostka_id_jednostki=NUMER`
3. Naciśnij F12, wejdź w „Konsola” i wklej:

   ```js
   copy([...document.querySelectorAll('a.load-photo-slider img')].map(i => i.src.match(/[0-9a-f]{64}/)[0]).join('\n'))
   ```

4. Wklej schowek do pliku, np. `lista1.txt`. Ponad 200 skanów: przejdź na drugą stronę listy i zrób `lista2.txt`.
5. `python akta.py dodaj 154 lista1.txt lista2.txt`. Program sprawdzi, czy liczba skanów się zgadza.

## Sprawdzanie przez człowieka

Odczyt modelu to szkic. Po porównaniu ze skanem popraw plik w `paczka/` i zapisz go ze swoim imieniem:
`python akta.py oddaj 80 4 --model claude-opus-5-6 --sprawdzil Kuba --popraw`.
W tekstach z `buduj` widać, co sprawdził człowiek, a czego jeszcze nie.

Inne źródła o Chojnicach, na później: [na-pozniej.md](na-pozniej.md). Co zdobyć samemu, bo nie ma tego w internecie: [do-zdobycia.md](do-zdobycia.md). Chojnice w listach krzyżackich, 1323–1522: [listy-krzyzackie.md](listy-krzyzackie.md). Wieś Chojniczki, wszystkie wzmianki: [chojniczki.md](chojniczki.md).

## Układ

- `akta/NR/skany.txt` – nazwy skanów, `akta/NR/odczyt/004.json` – odczyt skanu 4
- `zajete.tsv` – kto czyta którą jednostkę
- `kolejnosc.txt` – w jakiej kolejności czytać, od najciekawszych
- `paczka/`, `wynik/` – pliki robocze, nie trafiają na GitHuba (zdjęć nie kopiujemy, linkujemy do archiwum)

## Książki pomocnicze

[Uppenkamp, historia Chojnic, 1873](ksiazki/uppenkamp-1873/README.md): druk z domeny publicznej, przepisany w całości, osobno od akt.

[Tietz o zdobyciu Chojnic i pokoju z 1466, druk z 1766](ksiazki/tietz-1766/README.md): też przepisany w całości.

[Tietz o uczonych rodem z Chojnic, druk z 1763](ksiazki/tietz-1763/README.md): 24 opisane osoby i życiorys burmistrza Goedtkego.

[Podania z Chojnic i okolicy, 1837](ksiazki/podania-1837/README.md): dżuma w lipie, zatopione zamki, krwiopijcy z Zamartego, niemiecki i polski.  
[Rozprawa o wierności Chojnic, ok. 1700](ksiazki/boehm-1700/README.md): najstarsza znana nam praca o dziejach miasta, łacina i tłumaczenie.  
[Müller o klasztorze augustianów, 1829](ksiazki/mueller-1829/README.md): dzieje klasztoru z zaginionych zapisków Goedtkego, niemiecki i tłumaczenie.  
[Szkoła i gmachy gimnazjum, rocznik z 1886](ksiazki/gimnazjum-1886/gmachy.md): klasztor jezuitów, plan rozebrania fary, Rosjanie 1814, koniec augustianów.  
[Goebel o jezuitach i gimnazjum, 1866](ksiazki/goebel-1866/README.md): z rękopisów jezuitów, z listą 435 maturzystów.  
[Kroniki z XV wieku o bitwie z 1454](ksiazki/kroniki-xv-wiek/README.md): dwa opisy krzyżackie i gdański, do tego oblężenia z lat 1433, 1461 i 1466 oraz [wyprawy Nostitza z Chojnic w 1455](ksiazki/kroniki-xv-wiek/1454-1455-wojna-wokol-chojnic.md).  
[Długosz o oblężeniu z 1433, bitwie z 1454 i zdobyciu miasta w 1466](ksiazki/dlugosz/README.md): łacina i tłumaczenie.  
[Bielski o Chojnicach, 1597](ksiazki/bielski-1597/README.md): staropolska kronika.  
[Stryjkowski o Chojnicach, 1582](ksiazki/stryjkowski-1582/README.md): wiersz o bitwie z 1454 roku.

## Dokumenty

[Cztery dokumenty księcia Mściwoja II, 1275](dokumenty/1275-swornegacie-msciwoj.md): nadanie dla Swornychgaci z nazwą „Choyniz”, łacina i tłumaczenie.
[Wilkierz, czyli przepisy miasta, 1755](dokumenty/1755-wilkierz.md): niemiecki i tłumaczenie.  
[Oskarżenie o czary w Osowie, 1779](dokumenty/1779-czary-ossowo.md): z akt sądu w Chojnicach.  
[Przywilej miasta Chojnice, 1360](dokumenty/1360-04-24-przywilej-chojnic.md): tekst niemiecki z wydania z 1921 i tłumaczenie. Pozostałe dokumenty są w folderze [dokumenty](dokumenty).

## Dawne gazety

[Rosyjski generał zaskoczony w Chojnicach, 1759](gazety/1759-02-28-wienerisches-diarium.md): wiadomość z gazety wiedeńskiej.
[Konfederaci i pruscy huzarzy w Chojnicach, grudzień 1768](gazety/1769-01-11-wienerisches-diarium.md): wiadomość z gazety wiedeńskiej.
[Rada szuka zaginionego Riewoldta, 1774](gazety/1774-05-17-reichspostreuter.md): ogłoszenie burmistrzów i rady.
[List kupca o konfederatach w Chojnicach, 1769](gazety/1769-11-21-reichs-post-reuter.md): druk z domeny publicznej, przepisany w całości.
[List generała Kosińskiego z Chojnic, 1807](gazety/1807-02-12-berlinische-nachrichten.md): wojsko Dąbrowskiego w mieście w drodze na Gdańsk, druk z domeny publicznej.

[Nocny napad i zdobycie miasta przez Szwedów, 1656](dokumenty/1656-12-pufendorf-napad-i-zdobycie.md): opis Pufendorfa.  
[Chojnice w Związku Pruskim, 1440–1441](dokumenty/1440-1441-zwiazek-pruski.md): zebranie w mieście, przystąpienie i pierwsze nazwiska rajców.  
[Chojnice i Gdańsk w wojnie trzynastoletniej](dokumenty/1454-1466-simson-gdansk-i-chojnice.md) oraz [rozbójnik Matern, 1507](dokumenty/1507-matern-pod-chojnicami.md): z opracowań, które cytują gdańskie akta.  
[Groby, urny i kamień ofiarny pod Chojnicami, 1828](dokumenty/1828-groby-i-urny-pod-chojnicami.md): kurhany i cmentarzyska rozebrane przy budowie szosy, niemiecki i tłumaczenie.  
[Misy chrzcielne z chojnickich kościołów i Kosznajderzy, 1830–1838](dokumenty/1830-1838-misy-chrzcielne-i-kosznajderzy.md): listy kupca Benwitza i landrata von Tettau.  
[„Okolice Chojnic”, 1837](gazety/1837-04-08-przyjaciel-ludu.md): ludzie, stroje, wierzenia i wesela pod Chojnicami, druk z domeny publicznej.
