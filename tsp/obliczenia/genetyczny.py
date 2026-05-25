import random
from typing import List, Optional, Tuple

from instancja_tsp import losowa_trasa
from sasiedztwa import zamien_miasta, wstaw_miasto, optymalizacja_2opt


# ============================================================
#              FUNKCJA OCENY
# ============================================================

def ocena(instancja, trasa: List[int]) -> float:
    return instancja.dlugosc_trasy(trasa)


# ============================================================
#              SELEKCJE
# ============================================================

def selekcja_turniej(populacja: List[List[int]], instancja, k: int = 3) -> List[int]:
    kandydaci = random.sample(populacja, k)
    return min(kandydaci, key=lambda t: ocena(instancja, t))


def selekcja_ruletka(populacja: List[List[int]], instancja, eps: float = 1e-9) -> List[int]:
    wagi = [1.0 / (ocena(instancja, t) + eps) for t in populacja]
    suma = sum(wagi)
    los = random.uniform(0.0, suma)

    kum = 0.0
    for trasa, waga in zip(populacja, wagi):
        kum += waga
        if kum >= los:
            return trasa

    return populacja[-1]


def selekcja_rankingowa(populacja: List[List[int]], instancja) -> List[int]:
    posortowane = sorted(populacja, key=lambda t: ocena(instancja, t))
    rangi = list(range(len(posortowane), 0, -1))  # najlepszy ma największą rangę
    suma = sum(rangi)
    los = random.uniform(0.0, suma)

    kum = 0.0
    for trasa, ranga in zip(posortowane, rangi):
        kum += ranga
        if kum >= los:
            return trasa

    return posortowane[-1]


# ============================================================
#              KRZYŻOWANIA
# ============================================================

def krzyzowanie_OX(r1: List[int], r2: List[int]) -> List[int]:
    n = len(r1)
    i, j = sorted(random.sample(range(n), 2))

    dziecko: List[Optional[int]] = [None] * n
    dziecko[i:j] = r1[i:j]

    poz = j
    for m in r2:
        if m not in dziecko:
            if poz == n:
                poz = 0
            dziecko[poz] = m
            poz += 1

    return dziecko  # type: ignore


def krzyzowanie_PMX(r1: List[int], r2: List[int]) -> List[int]:
    n = len(r1)
    i, j = sorted(random.sample(range(n), 2))

    dziecko: List[Optional[int]] = [None] * n
    dziecko[i:j] = r1[i:j]

    for k in range(i, j):
        if r2[k] not in dziecko:
            m = r2[k]
            poz = k
            while dziecko[poz] is not None:
                poz = r2.index(r1[poz])
            dziecko[poz] = m

    for k in range(n):
        if dziecko[k] is None:
            dziecko[k] = r2[k]

    return dziecko  # type: ignore


def krzyzowanie_CX(r1: List[int], r2: List[int]) -> List[int]:
    n = len(r1)
    dziecko: List[Optional[int]] = [None] * n

    index = 0
    cykl = []

    while True:
        cykl.append(index)
        index = r1.index(r2[index])
        if index in cykl:
            break

    for i in range(n):
        dziecko[i] = r1[i] if i in cykl else r2[i]

    return dziecko  # type: ignore


# ============================================================
#              MUTACJA
# ============================================================

def mutacja(trasa: List[int], prawd: float = 0.1, typ: str = "zamiana") -> List[int]:
    if random.random() < prawd:
        i, j = random.sample(range(len(trasa)), 2)

        if typ == "zamiana":
            return zamien_miasta(trasa, i, j)

        if typ == "wstawianie":
            return wstaw_miasto(trasa, i, j)

        if typ == "2opt":
            return optymalizacja_2opt(trasa, i, j)

        raise ValueError("Nieznany typ mutacji")

    return trasa


# ============================================================
#              ALGORYTM GENETYCZNY
# ============================================================

def algorytm_genetyczny(
    instancja,
    rozmiar_populacji: int = 80,
    liczba_pokolen: int = 300,
    prawd_krzyzowania: float = 0.9,
    prawd_mutacji: float = 0.1,
    metoda_selekcji: str = "turniej",
    metoda_krzyzowania: str = "OX",
    typ_mutacji: str = "zamiana",
) -> Tuple[List[int], float]:

    selekcje = {
        "turniej": selekcja_turniej,
        "ruletka": selekcja_ruletka,
        "ranking": selekcja_rankingowa
    }

    krzyzowania = {
        "OX": krzyzowanie_OX,
        "PMX": krzyzowanie_PMX,
        "CX": krzyzowanie_CX
    }

    wybierz_selekcje = selekcje[metoda_selekcji]
    wybierz_cross = krzyzowania[metoda_krzyzowania]

    n = instancja.liczba_miast
    populacja = [losowa_trasa(n) for _ in range(rozmiar_populacji)]

    najlepsza_trasa = populacja[0].copy()
    najlepsza_dl = ocena(instancja, najlepsza_trasa)

    for _ in range(liczba_pokolen):
        nowa_populacja = []

        elita = min(populacja, key=lambda t: ocena(instancja, t)).copy()
        nowa_populacja.append(elita)

        while len(nowa_populacja) < rozmiar_populacji:
            r1 = wybierz_selekcje(populacja, instancja)
            r2 = wybierz_selekcje(populacja, instancja)

            if random.random() < prawd_krzyzowania:
                dziecko = wybierz_cross(r1, r2)
            else:
                dziecko = r1.copy()

            dziecko = mutacja(dziecko, prawd_mutacji, typ_mutacji)
            nowa_populacja.append(dziecko)

        populacja = nowa_populacja

        for osobnik in populacja:
            dl = ocena(instancja, osobnik)
            if dl < najlepsza_dl:
                najlepsza_dl = dl
                najlepsza_trasa = osobnik.copy()

    return najlepsza_trasa, najlepsza_dl
