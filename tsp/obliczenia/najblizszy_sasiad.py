from instancja_tsp import InstancjaTSP

"""
===============================================================
    Moduł: najblizszy_sasiad.py

    Algorytm najbliższego sąsiada, nie powtarzamy go 5 razy dla każdej kombinacji, bo jest to aglorytm deterministyczny, 
    więc wynik przy tym samym mieście startowowym będzie taki sam. W zamian za to sprawdzamy każde miasto
    jako miasto startowe. Miasto startowe jest tu jedynym parametrem.
===============================================================
"""

def najblizszy_sasiad(instancja: InstancjaTSP, startowe_miasto: int = 0):

    # Liczba miast
    n = instancja.liczba_miast

    # Zbiór miast jeszcze nieodwiedzonych
    nieodwiedzone = set(range(n))

    # Inicjalizacja trasy miastem startowym
    trasa = [startowe_miasto]
    nieodwiedzone.remove(startowe_miasto)

    # Aktualnie odwiedzane miasto
    aktualne_miasto = startowe_miasto

    # Główna pętla algorytmu NN
    while nieodwiedzone:

        # Wybór najbliższego nieodwiedzonego miasta
        nastepne_miasto = min(
            nieodwiedzone,
            key=lambda m: instancja.macierz_odleglosci[aktualne_miasto, m]
        )

        # Dodanie miasta do trasy
        trasa.append(nastepne_miasto)

        # Usunięcie miasta ze zbioru nieodwiedzonych
        nieodwiedzone.remove(nastepne_miasto)

        # Aktualizacja aktualnego miasta
        aktualne_miasto = nastepne_miasto

    # Obliczenie długości pełnego cyklu (powrót do miasta startowego)
    dlugosc = instancja.dlugosc_trasy(trasa)

    return trasa, dlugosc
