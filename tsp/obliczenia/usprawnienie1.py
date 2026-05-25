import math
import random
from instancja_tsp import losowa_trasa
from sasiedztwa import losowy_sasiad


def usprawnienie1(instancja,
               typ_ruchu="zamiana",
               temperatura_poczatkowa=1000,
               wspolczynnik_chlodzenia=0.995,
               iteracje_na_temp=100,
               temperatura_minimalna=0.001):
    """
    Symulowane wyżarzanie (SA) z adaptacyjnym chłodzeniem.
    """

    # --- 1. Losowa trasa startowa ---
    trasa = losowa_trasa(instancja.liczba_miast)
    dlugosc = instancja.dlugosc_trasy(trasa)

    najlepsza_trasa = trasa[:]
    najlepsza_dlugosc = dlugosc

    T = temperatura_poczatkowa

    # --- 2. Główna pętla SA ---
    while T > temperatura_minimalna:

        liczba_popraw = 0   # do adaptacyjnego chłodzenia

        for _ in range(iteracje_na_temp):

            # generujemy sąsiada
            sasiad = losowy_sasiad(trasa, typ_ruchu)
            dl_sasiada = instancja.dlugosc_trasy(sasiad)

            delta = dl_sasiada - dlugosc

            if delta < 0:
                trasa = sasiad
                dlugosc = dl_sasiada
                liczba_popraw += 1
            else:
                prawdopodobienstwo = math.exp(-delta / T)
                if random.random() < prawdopodobienstwo:
                    trasa = sasiad
                    dlugosc = dl_sasiada

        # --- aktualizacja najlepszego ---
        if dlugosc < najlepsza_dlugosc:
            najlepsza_trasa = trasa[:]
            najlepsza_dlugosc = dlugosc

        # ============================
        #   ADAPTACYJNE CHŁODZENIE
        # ============================
        if liczba_popraw > iteracje_na_temp * 0.2:
            # dużo popraw chłodzimy wolniej
            T *= wspolczynnik_chlodzenia
        else:
            # mało popraw chłodzimy szybciej
            T *= wspolczynnik_chlodzenia * 0.95

    return najlepsza_trasa, najlepsza_dlugosc
