"""Akta miasta Chojnic: od skanu do tekstu. Polecenia: stan, dodaj, zajmij, wez, oddaj, sprawdz, buduj, szukaj."""

import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

KATALOG = Path(__file__).resolve().parent
AKTA, PACZKA, WYNIK = KATALOG / "akta", KATALOG / "paczka", KATALOG / "wynik"
ZAJETE = KATALOG / "zajete.tsv"
ZDJECIA = "https://photos.szukajwarchiwach.gov.pl/"
STRONA = "https://www.szukajwarchiwach.gov.pl"
RODZAJE = ("tekst", "tabela", "okładka", "plansza", "pusta", "powtórzony skan")
POLA = {"rodzaj", "jezyk", "strony", "streszczenie", "osoby", "miejsca", "daty", "uwagi"}


def jednostki():
    with (KATALOG / "jednostki.tsv").open(encoding="utf-8", newline="") as plik:
        wiersze = list(csv.DictReader(plik, delimiter="\t", quoting=csv.QUOTE_NONE))
    spis = {}
    for w in wiersze:
        czesci = w["sygnatura"].split("/")
        # numer zajęty już przez inny zbiór dostaje z przodu numer zespołu, np. 354-206
        spis[f"{czesci[1]}-{czesci[-1]}" if czesci[-1] in spis else czesci[-1]] = w
    return spis


def jednostka(nr):
    spis = jednostki()
    if nr not in spis:
        raise SystemExit(f"Nie ma jednostki {nr}. Numer to ostatnia część sygnatury, np. 80 albo 32a, a gdy się powtarza, z numerem zespołu, np. 354-206.")
    return spis[nr]


def skany(nr):
    plik = AKTA / nr / "skany.txt"
    return plik.read_text(encoding="utf-8").split() if plik.exists() else []


def odczyt(nr, skan):
    return AKTA / nr / "odczyt" / f"{skan:03}.json"


def zajete():
    if not ZAJETE.exists():
        return {}
    return dict(w.split("\t") for w in ZAJETE.read_text(encoding="utf-8").splitlines() if w)


def nastepne(kto):
    """Wolne i nieprzeczytane jednostki w kolejności z kolejnosc.txt."""
    wiersze = (KATALOG / "kolejnosc.txt").read_text(encoding="utf-8").splitlines()
    numery = [nr for w in wiersze for nr in w.split("#")[0].split()]
    return [nr for nr in numery if nr not in kto and any(not odczyt(nr, n).exists() for n in range(1, len(skany(nr)) + 1))]


def zapisz(plik, tekst):
    plik.parent.mkdir(parents=True, exist_ok=True)
    plik.write_bytes(tekst.encode("utf-8"))


def stan(_):
    kto = zajete()
    suma = gotowe = 0
    for nr, w in jednostki().items():
        ile = int(w["skanow"])
        if not ile:
            continue
        zrobione = len(list((AKTA / nr / "odczyt").glob("*.json")))
        suma, gotowe = suma + ile, gotowe + zrobione
        lista = "gotowa do czytania" if skany(nr) else "brak listy skanów"
        print(f"{nr:>5}  {zrobione:>3}/{ile:<3}  {w['lata'][:20]:<20} {kto.get(nr, '-'):<12} {lista:<19} {w['tytul'][:70]}")
    print(f"\nPrzeczytane: {gotowe} z {suma} skanów")
    print(f"Następne wolne według kolejnosc.txt: {', '.join(nastepne(kto)[:5]) or 'brak'}")


def dodaj(o):
    w = jednostka(o.nr)
    if (AKTA / o.nr / "odczyt").exists():
        raise SystemExit(f"Jednostka {o.nr} ma już odczyty, jej listy skanów nie wolno podmienić.")
    nazwy = [n for p in o.plik for n in re.findall(r"\b[0-9a-f]{64}\b", Path(p).read_text(encoding="utf-8-sig"))]
    if len(set(nazwy)) != len(nazwy):
        raise SystemExit("Ta sama nazwa skanu występuje dwa razy. Sprawdź, czy nie wkleiłeś jednej strony dwukrotnie.")
    if len(nazwy) != int(w["skanow"]):
        raise SystemExit(f"Nazw jest {len(nazwy)}, a jednostka ma {w['skanow']} skanów. Potrzebne są wszystkie strony listy.")
    zapisz(AKTA / o.nr / "skany.txt", "\n".join(nazwy) + "\n")
    print(f"Dodano jednostkę {o.nr}: {len(nazwy)} skanów")


def zajmij(o):
    jednostka(o.nr)
    kto = zajete()
    if kto.get(o.nr, o.kto) != o.kto:
        raise SystemExit(f"Jednostkę {o.nr} czyta już {kto[o.nr]}.")
    kto[o.nr] = o.kto
    zapisz(ZAJETE, "".join(f"{nr}\t{osoba}\n" for nr, osoba in sorted(kto.items())))
    print(f"Jednostka {o.nr}: {o.kto}. Wyślij teraz zajete.tsv, żeby druga osoba to zobaczyła.")


def pobierz(nazwa, cel):
    if cel.exists():
        return
    for proba in range(6):
        if proba:
            time.sleep(10 * proba)  # serwer archiwum często odpowiada 502 i po chwili działa
        try:
            pytanie = urllib.request.Request(f"{ZDJECIA}{nazwa}_max", headers={"User-Agent": "AktaChojnic/1.0"})
            with urllib.request.urlopen(pytanie, timeout=60) as odpowiedz:
                dane = odpowiedz.read()
        except urllib.error.HTTPError as blad:
            if blad.code not in (429, 500, 502, 503, 504):
                raise SystemExit(f"Archiwum odmówiło: {blad}") from None
            continue
        except OSError:
            continue
        if dane.startswith(b"\xff\xd8") and dane.rstrip(b"\0").endswith(b"\xff\xd9"):
            cel.parent.mkdir(parents=True, exist_ok=True)
            cel.write_bytes(dane)
            return
    raise SystemExit("Archiwum nie oddaje zdjęcia mimo 6 prób. Spróbuj ponownie za kilka minut.")


def potnij(zdjecie):
    """Cztery ćwiartki z zakładką. Całe zdjęcie model dostaje zmniejszone, a na drobne pismo to za mało."""
    from PIL import Image

    czesci = []
    with Image.open(zdjecie) as obraz:
        szer, wys = obraz.size
        for bok, x in (("lewa", 0), ("prawa", 0.46)):
            for pion, y in (("gora", 0), ("dol", 0.46)):
                cel = zdjecie.with_name(f"{zdjecie.stem}-{bok}-{pion}.jpg")
                obraz.crop((int(x * szer), int(y * wys), int((x + 0.54) * szer), int((y + 0.54) * wys))).save(cel, quality=92)
                czesci.append(cel)
    return czesci


def wez(o):
    w, nazwy = jednostka(o.nr), skany(o.nr)
    if not nazwy:
        raise SystemExit(f"Jednostka {o.nr} nie ma jeszcze listy skanów. Zobacz „Dodanie jednostki” w README.md.")
    if o.skan and not 1 <= o.skan <= len(nazwy):
        raise SystemExit(f"Jednostka {o.nr} ma skany od 1 do {len(nazwy)}.")
    wolne = [o.skan] if o.skan else [n for n in range(1, len(nazwy) + 1) if not odczyt(o.nr, n).exists()][: o.ile]
    if not wolne:
        raise SystemExit(f"Jednostka {o.nr} jest przeczytana w całości.")
    print(f"{w['sygnatura']} | {w['tytul']} | {w['lata']}\nZasady odczytu: {KATALOG / 'instrukcja.md'}")
    for n in wolne:
        zdjecie = PACZKA / f"{o.nr}-{n:03}.jpg"
        pobierz(nazwy[n - 1], zdjecie)
        print(f"\n=== skan {n} z {len(nazwy)} ===\nCałość: {zdjecie}")
        for czesc in potnij(zdjecie):
            print(f"Część:  {czesc}")
        print(f"Zapisz odczyt w: {zdjecie.with_suffix('.json')}")
        print(f"Potem: python akta.py oddaj {o.nr} {n} --model DOKLADNA-NAZWA-MODELU")


def bledy(d):
    if not isinstance(d, dict) or set(d) != POLA:
        return [f"potrzebne są dokładnie pola: {', '.join(sorted(POLA))}"]
    zle = []
    if d["rodzaj"] not in RODZAJE:
        zle.append(f"rodzaj musi być jednym z: {', '.join(RODZAJE)}")
    zle += [f"{pole} musi być tekstem" for pole in ("jezyk", "streszczenie", "uwagi") if not isinstance(d[pole], str)]
    for pole in ("miejsca", "daty"):
        if not isinstance(d[pole], list) or not all(isinstance(x, str) for x in d[pole]):
            zle.append(f"{pole} musi być listą tekstów")
    if not isinstance(d["strony"], list) or not all(
        isinstance(s, dict)
        and set(s) == {"strona", "karta", "tekst"}
        and s["strona"] in ("lewa", "prawa", "cała")
        and isinstance(s["karta"], str)
        and isinstance(s["tekst"], list)
        and all(isinstance(linia, str) and "\n" not in linia for linia in s["tekst"])
        for s in d["strony"]
    ):
        zle.append('strony: lista {"strona": "lewa|prawa|cała", "karta": "...", "tekst": ["wiersz", ...]}')
    elif d["rodzaj"] in ("tekst", "tabela") and not any(s["tekst"] for s in d["strony"]):
        zle.append(f"rodzaj „{d['rodzaj']}”, a nie ma żadnego wiersza tekstu")
    elif d["rodzaj"] == "powtórzony skan" and (d["strony"] or not re.search(r"\bskan\w* \d", str(d["uwagi"]))):
        zle.append("powtórzony skan: strony mają być puste, a uwagi mają podać, który skan się powtarza, np. „To samo co na skanie 92.”")
    if not isinstance(d["osoby"], list) or not all(
        isinstance(x, list) and len(x) == 4 and all(isinstance(y, str) for y in x) and x[0] for x in d["osoby"]
    ):
        zle.append('osoby: lista ["zapis w źródle", "forma ujednolicona", "rola lub zawód", "miejsce"]')
    if zle:
        return zle
    calosc = " ".join(linia for s in d["strony"] for linia in s["tekst"])
    zwarty = re.sub(r"\W", "", calosc)
    # osoba spoza tekstu to najczęściej wymysł modelu
    return [
        f"osoby: „{x[0]}” nie występuje w tekście w takim zapisie"
        for x in d["osoby"]
        if re.sub(r"\W", "", x[0]) not in zwarty
    ]


def oddaj(o):
    jednostka(o.nr)
    if not 1 <= o.skan <= len(skany(o.nr)):
        raise SystemExit(f"Jednostka {o.nr} nie ma skanu {o.skan}.")
    zrodlo, cel = PACZKA / f"{o.nr}-{o.skan:03}.json", odczyt(o.nr, o.skan)
    try:
        dane = json.loads(zrodlo.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as blad:
        raise SystemExit(f"{zrodlo}: {blad}") from None
    if zle := bledy(dane):
        raise SystemExit("Nie zapisano. Popraw i uruchom ponownie:\n- " + "\n- ".join(zle))
    if cel.exists() and not o.popraw:
        raise SystemExit(f"Skan {o.skan} jest już przeczytany. Jeśli to poprawka, dodaj --popraw.")
    dane = {"skan": o.skan, "czytal": {"model": o.model, "dnia": date.today().isoformat()}, "sprawdzil": o.sprawdzil, **dane}
    zapisz(cel, json.dumps(dane, ensure_ascii=False, indent=1) + "\n")
    print(f"Zapisano {cel.relative_to(KATALOG)}")


def wszystkie():
    kolejnosc = list(jednostki())
    for nr in sorted((p.name for p in AKTA.glob("*") if p.is_dir()), key=lambda n: kolejnosc.index(n) if n in kolejnosc else -1):
        for plik in sorted((AKTA / nr / "odczyt").glob("*.json")):
            yield nr, plik, json.loads(plik.read_text(encoding="utf-8"))


def sprawdz(_):
    zle, spis, ile = [], jednostki(), 0
    for folder in AKTA.glob("*"):
        if folder.name not in spis:
            zle.append(f"{folder.name}: nie ma takiej jednostki")
        elif len(skany(folder.name)) != int(spis[folder.name]["skanow"]):
            zle.append(f"{folder.name}: niepełna lista skanów")
    for nr, plik, d in wszystkie():
        ile += 1
        gdzie = f"{nr}/{plik.name}"
        if not isinstance(d.get("skan"), int) or plik.name != f"{d['skan']:03}.json" or not 1 <= d["skan"] <= len(skany(nr)):
            zle.append(f"{gdzie}: zły numer skanu")
        if not isinstance(d.get("czytal"), dict) or not isinstance(d.get("sprawdzil"), str):
            zle.append(f"{gdzie}: brak pól czytal lub sprawdzil")
        zle += [f"{gdzie}: {b}" for b in bledy({k: v for k, v in d.items() if k not in ("skan", "czytal", "sprawdzil")})]
    if zle:
        raise SystemExit("\n".join(zle))
    print(f"W porządku: {ile} odczytów")


def buduj(_):
    spis, teksty, osoby = jednostki(), {}, ["jednostka\tskan\tzapis\tforma\trola\tmiejsce\tlink"]
    for nr, _plik, d in wszystkie():
        link = f"{STRONA}/skan/-/skan/{skany(nr)[d['skan'] - 1]}"
        w = spis[nr]
        t = teksty.setdefault(nr, [f"# {w['tytul']}\n\n{w['sygnatura']}, {w['lata']}\n"])
        kto = f"sprawdził(a): {d['sprawdzil']}" if d["sprawdzil"] else "niesprawdzone przez człowieka"
        t.append(f"## Skan {d['skan']}\n\n[Zobacz skan]({link}) · {d['czytal']['model']} · {kto}\n")
        if d["streszczenie"]:
            t.append(f"**Streszczenie:** {d['streszczenie']}\n")
        for s in d["strony"]:
            if s["tekst"]:
                karta = f", karta {s['karta']}" if s["karta"] else ""
                t.append(f"*Strona {s['strona']}{karta}*\n\n```\n" + "\n".join(s["tekst"]) + "\n```\n")
        if d["uwagi"]:
            t.append(f"Uwagi: {d['uwagi']}\n")
        osoby += ["\t".join([nr, str(d["skan"]), *(re.sub(r"\s+", " ", x) for x in o), link]) for o in d["osoby"]]
    for nr, t in teksty.items():
        zapisz(WYNIK / f"{nr}.md", "\n".join(t))
    zapisz(WYNIK / "osoby.tsv", "\ufeff" + "\n".join(osoby) + "\n")  # BOM, żeby Excel pokazał polskie litery
    print(f"Zapisano {len(teksty)} jednostek i {len(osoby) - 1} osób w {WYNIK}")


def szukaj(o):
    slowo, ile = o.slowo.casefold(), 0
    for nr, _plik, d in wszystkie():
        linie = [linia for s in d["strony"] for linia in s["tekst"]] + [d["streszczenie"]] + [" | ".join(x) for x in d["osoby"]]
        for linia in linie:
            if slowo in linia.casefold():
                ile += 1
                print(f"{nr}, skan {d['skan']}: {linia}")
    print(f"Znaleziono: {ile}")


def main():
    for strumien in (sys.stdout, sys.stderr):
        strumien.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    pod = p.add_subparsers(required=True)

    def polecenie(funkcja, opis):
        nowe = pod.add_parser(funkcja.__name__, help=opis)
        nowe.set_defaults(run=funkcja)
        return nowe

    polecenie(stan, "co jest zrobione i kto co czyta")
    a = polecenie(dodaj, "zapisz listę skanów jednostki")
    a.add_argument("nr")
    a.add_argument("plik", nargs="+", help="pliki z nazwami skanów, w kolejności stron listy")
    a = polecenie(zajmij, "zarezerwuj jednostkę dla siebie")
    a.add_argument("nr")
    a.add_argument("kto")
    a = polecenie(wez, "pobierz kolejne nieprzeczytane skany")
    a.add_argument("nr")
    a.add_argument("--ile", type=int, default=1)
    a.add_argument("--skan", type=int, help="konkretny skan, także już przeczytany")
    a = polecenie(oddaj, "sprawdź i zapisz odczyt z paczki")
    a.add_argument("nr")
    a.add_argument("skan", type=int)
    a.add_argument("--model", required=True, help="kto czytał: nazwa modelu albo „człowiek”")
    a.add_argument("--sprawdzil", default="", help="imię osoby, która porównała tekst ze skanem")
    a.add_argument("--popraw", action="store_true", help="zastąp wcześniejszy odczyt")
    polecenie(sprawdz, "sprawdź wszystkie zapisane odczyty")
    polecenie(buduj, "złóż teksty do czytania i listę osób w folderze wynik")
    polecenie(szukaj, "znajdź słowo w odczytach").add_argument("slowo")
    o = p.parse_args()
    o.run(o)


if __name__ == "__main__":
    main()
