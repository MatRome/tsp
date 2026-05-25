import random

def zamien_miasta(trasa: list, i: int, j: int) -> list:
    """
    Zamienia miejscami dwa miasta w trasie — operator "swap".
    """
    nowa_trasa = trasa.copy()            # kopiujemy trasę, żeby nie modyfikować oryginału
    nowa_trasa[i], nowa_trasa[j] = (
        nowa_trasa[j], nowa_trasa[i]
    )                                     # zamieniamy elementy indeksów i oraz j
    return nowa_trasa                     # zwracamy nową trasę


def wstaw_miasto(trasa: list, i: int, j: int) -> list:
    """
    Przenosi miasto z pozycji i na pozycję j — operator "insert".
    """
    nowa_trasa = trasa.copy()            # kopia trasy
    miasto = nowa_trasa.pop(i)           # usuwamy miasto z pozycji i
    nowa_trasa.insert(j, miasto)         # wstawiamy je na pozycję j
    return nowa_trasa                     # zwracamy zmodyfikowaną trasę


def optymalizacja_2opt(trasa: list, i: int, k: int) -> list:
    """
    operator 2-opt — odwraca fragment trasy od indeksu i do k.
    """
    nowa_trasa = trasa.copy()               # kopia trasy
    nowa_trasa[i:k+1] = reversed(
        nowa_trasa[i:k+1]
    )                                        # odwracamy wskazany podciąg
    return nowa_trasa                        # zwracamy trasę po 2-opt


def losowy_sasiad(trasa: list, typ_ruchu: str) -> list:
    """
    Generuje losowe rozwiązanie sąsiednie zgodnie z wybraną metodą.

    Parametry:
        trasa (list) — aktualna trasa
        typ_ruchu (str):
            'zamiana'    - operator swap
            'wstawianie' - operator insert
            '2opt'       - operator 2-opt

    Zwraca:
        nową trasę (list) po zastosowaniu wskazanego ruchu.
    """
    n = len(trasa)                          # długość trasy
    i, j = sorted(random.sample(
        range(n), 2)
    )                                       # losujemy dwa różne indeksy i < j

    if typ_ruchu == "zamiana":             # wybór operatora
        return zamien_miasta(trasa, i, j)

    elif typ_ruchu == "wstawianie":
        return wstaw_miasto(trasa, i, j)

    elif typ_ruchu == "2opt":
        return optymalizacja_2opt(trasa, i, j)

    else:
        raise ValueError(
            f"Nieznany typ ruchu: {typ_ruchu}"
        )                                   # zabezpieczenie przed błędnym parametrem
