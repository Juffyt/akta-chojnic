# Stan prac i ustalenia

Notatka dla Claude Code na innym komputerze. Stan z 28 grudnia 2026. Liczby bieżące pokazuje `python akta.py stan`.

## Kto co robi

- **Kuba (`blayer`)** czyta akta z Bydgoszczy (jednostki 32–157) i idzie według [kolejnosc.txt](kolejnosc.txt). Tych jednostek nie zajmujemy ani nie czytamy.
- **Właściciel repozytorium (`Juffyt`)** szuka nowych źródeł i opracowuje rzeczy spoza Bydgoszczy.
- Nowości z Warszawy, Poznania i Szczecina są w programie jako 2104, 354-206, 4203 i 9-188. Są w kolejce dla Kuby po etapie 1.

## Zrobione

- Jednostka 32a, listy z Gdańska i prośba z Gorzowa.
- [Uppenkamp, historia Chojnic, 1873](ksiazki/uppenkamp-1873/README.md): przepisana, bez tłumaczenia (taka była decyzja).
- Dwa listy z dawnych gazet: [1769](gazety/1769-11-21-reichs-post-reuter.md) i [1807](gazety/1807-02-12-berlinische-nachrichten.md).
- Dziesięć tur szukania źródeł i audyt: [na-pozniej.md](na-pozniej.md), wybór w [co-warto.md](co-warto.md), rzeczy bez skanów w [bez-skanow.md](bez-skanow.md).
- [do-zdobycia.md](do-zdobycia.md): zbiór rzeczy do samodzielnego zdobycia, z numerami i kolejnością.
- Kontrola prac Kuby 28 grudnia: cztery fragmenty porównane ze skanami, bez błędów. Najmniej pewna jest jednostka 82. Żadnego jego odczytu nie sprawdził jeszcze człowiek.

## Do zrobienia

1. **Gazety wiedeńskie (ANNO).** Strona sprawdza, czy to człowiek: test przechodzi właściciel w swojej przeglądarce. Numery z „Conitz”:

- gazeta `wrz`: [08.09.1706](https://anno.onb.ac.at/cgi-content/anno?aid=wrz&datum=17060908&query=%22Conitz%22&ref=anno-search), [28.02.1759](https://anno.onb.ac.at/cgi-content/anno?aid=wrz&datum=17590228&query=%22Conitz%22&ref=anno-search), [02.05.1759](https://anno.onb.ac.at/cgi-content/anno?aid=wrz&datum=17590502&query=%22Conitz%22&ref=anno-search), [13.06.1759](https://anno.onb.ac.at/cgi-content/anno?aid=wrz&datum=17590613&query=%22Conitz%22&ref=anno-search), [31.12.1768](https://anno.onb.ac.at/cgi-content/anno?aid=wrz&datum=17681231&query=%22Conitz%22&ref=anno-search), [11.01.1769](https://anno.onb.ac.at/cgi-content/anno?aid=wrz&datum=17690111&query=%22Conitz%22&ref=anno-search), [01.11.1794](https://anno.onb.ac.at/cgi-content/anno?aid=wrz&datum=17941101&query=%22Conitz%22&ref=anno-search)
- gazeta `gdv`: [08.03.1760](https://anno.onb.ac.at/cgi-content/anno?aid=gdv&datum=17600308&query=%22Conitz%22&ref=anno-search)
- gazeta `rpr`: [28.07.1767](https://anno.onb.ac.at/cgi-content/anno?aid=rpr&datum=17670728&query=%22Conitz%22&ref=anno-search), [29.11.1770](https://anno.onb.ac.at/cgi-content/anno?aid=rpr&datum=17701129&query=%22Conitz%22&ref=anno-search), [17.05.1774](https://anno.onb.ac.at/cgi-content/anno?aid=rpr&datum=17740517&query=%22Conitz%22&ref=anno-search), [12.07.1774](https://anno.onb.ac.at/cgi-content/anno?aid=rpr&datum=17740712&query=%22Conitz%22&ref=anno-search)

2. **[Katalog dawnych ksiąg miejskich](https://www.stadtbuecher.de/de/stadtbuecher/polen/woiwodschaft-pommern/konitz/)**: zamknięty dla gości do 6 stycznia 2027, sprawdzić zaraz potem.
3. **Muzeum w Wejherowie:** zapytać o egzemplarz „Historii Chojnic” Goedtkego i jego kronikę 1742–1748. Mail odłożony, wysyła go właściciel.
4. **Archiwa, które nie odpowiadały:** brytyjskie (Kew) i duńskie. Gazety amerykańskie w Library of Congress: test robota przechodzi właściciel.
5. **Do przepisania na prośbę:** Goedtke 1724 (odłożony) i 1845, Tietz 1766, przywileje augustianów, gazetka z 1656 i list z 1657, warunki poddania z 1656, notatki z gazet holenderskich i szwedzkich, Brillowski, Benwitz, pastorzy 1753.
6. **AGAD:** cztery jednostki starostwa człuchowskiego ze skanami (362 skany) i rewizja z 1564 czekają na decyzję, czy dodać je do programu. Najpierw sprawdzić, ile mówią o Chojnicach.
7. **Wizytacja z lat 1652–1653**, druk w domenie publicznej, trzy części: [do-zdobycia.md](do-zdobycia.md#pelplin-archiwum-diecezjalne). Znaleźć strony o Chojnicach i zdecydować, czy je przepisać.
8. **Źródła miejscowe:** zapytać muzeum, farę i parafie w okolicy, potem Pelplin o gotowe skany. Lista: [do-zdobycia.md](do-zdobycia.md#chojnice-na-miejscu). Maile wysyła właściciel.

## Ustalenia

- Metryk i akt USC z Chojnic nie przepisujemy, bo zindeksowało je PTG. Jego bazy nie kopiujemy: [szczegóły](do-zdobycia.md#metryki-i-akta-stanu-cywilnego-już-spisane).
- Baza ma być jak najobszerniejsza, ale bez powtórzeń: przed dopisaniem źródła przeszukaj `na-pozniej.md`, `co-warto.md` i `bez-skanow.md`.
- Teksty chronione prawem autorskim tylko linkujemy.
- Testów robota nie omijamy. Pliki pobieramy na dysk dopiero po zgodzie właściciela, poza skanami, które pobiera `akta.py`.
- Maile do archiwów i zamówienia skanów robi właściciel.
- Z właścicielem rozmawiaj po polsku i prostym językiem.

## Start na Macu

```
git clone https://github.com/Juffyt/akta-chojnic.git
cd akta-chojnic
python3 -m pip install -r requirements.txt
python3 akta.py stan
```

Na Macu zamiast `python` pisz `python3`. Żeby wysyłać zmiany, zaloguj się raz przez `gh auth login`.
