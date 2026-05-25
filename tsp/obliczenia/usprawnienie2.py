from instancja_tsp import InstancjaTSP
from sasiedztwa import optymalizacja_2opt

def usprawnienie2(instancja: InstancjaTSP, startowe_miasto: int = 0):

    # Liczba miast
    n = instancja.liczba_miast

    # Zbiór miast jeszcze nieodwiedzonych
    nieodwiedzone = set(range(n))

    # Inicjalizacja trasy miastem startowym
    trasa = [startowe_miasto]
    nieodwiedzone.remove(startowe_miasto)

    # Aktualnie odwiedzane miasto
    aktualne_miasto = startowe_miasto

    # Główna pętla NN
    while nieodwiedzone:

        nastepne_miasto = min(
            nieodwiedzone,
            key=lambda m: instancja.macierz_odleglosci[aktualne_miasto, m]
        )

        trasa.append(nastepne_miasto)
        nieodwiedzone.remove(nastepne_miasto)
        aktualne_miasto = nastepne_miasto

    # ====== ULEPSZENIE: lokalna optymalizacja 2-opt ======
    poprawa = True
    while poprawa:
        poprawa = False
        for i in range(1, n - 2):
            for j in range(i + 1, n - 1):
                nowa = optymalizacja_2opt(trasa, i, j)
                if instancja.dlugosc_trasy(nowa) < instancja.dlugosc_trasy(trasa):
                    trasa = nowa
                    poprawa = True

    # Obliczenie długości pełnego cyklu
    dlugosc = instancja.dlugosc_trasy(trasa)

    return trasa, dlugosc
