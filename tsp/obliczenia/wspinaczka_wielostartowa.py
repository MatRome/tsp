from instancja_tsp import losowa_trasa
from sasiedztwa import losowy_sasiad

def wspinaczka(instancja, trasa_startowa, typ_ruchu="zamiana", maks_bez_poprawy=100):

    trasa = trasa_startowa[:]
    dlugosc = instancja.dlugosc_trasy(trasa)

    licznik_bez_poprawy = 0

    while licznik_bez_poprawy < maks_bez_poprawy:

        sasiad = losowy_sasiad(trasa, typ_ruchu)
        dlugosc_sasiada = instancja.dlugosc_trasy(sasiad)

        if dlugosc_sasiada < dlugosc:
            trasa = sasiad
            dlugosc = dlugosc_sasiada
            licznik_bez_poprawy = 0
        else:
            licznik_bez_poprawy += 1

    return trasa, dlugosc

def wspinaczka_wielostartowa(instancja,
                           liczba_iteracji=20,
                           typ_ruchu="zamiana",
                           maks_bez_poprawy=100):

    najlepsza_trasa = None
    najlepsza_dlugosc = float("inf")

    # iteracje IHC (multi-start)
    for _ in range(liczba_iteracji):

        # losowy start
        trasa_startowa = losowa_trasa(instancja.liczba_miast)

        # wspinaczka od losowego startu
        trasa, dlugosc = wspinaczka(
            instancja,
            trasa_startowa,
            typ_ruchu,
            maks_bez_poprawy
        )

        # aktualizacja najlepszego wyniku
        if dlugosc < najlepsza_dlugosc:
            najlepsza_dlugosc = dlugosc
            najlepsza_trasa = trasa

    return najlepsza_trasa, najlepsza_dlugosc
