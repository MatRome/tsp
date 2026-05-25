import math
import random
from instancja_tsp import losowa_trasa
from sasiedztwa import losowy_sasiad

def wyzarzanie(instancja,
               typ_ruchu="zamiana",
               temperatura_poczatkowa=1000,
               wspolczynnik_chlodzenia=0.995,
               iteracje_na_temp=100,
               temperatura_minimalna=0.001):

    # --- 1. Losowa trasa startowa ---
    trasa = losowa_trasa(instancja.liczba_miast)      # generujemy losową permutację miast
    dlugosc = instancja.dlugosc_trasy(trasa)     # liczymy długość tej trasy

    najlepsza_trasa = trasa[:]       # zapisujemy jako dotychczas najlepszą
    najlepsza_dlugosc = dlugosc

    T = temperatura_poczatkowa   # ustawiamy temperaturę startową

    # --- 2. Główna pętla SA – chłodzenie systemu ---
    while T > temperatura_minimalna:

        # przy każdej temperaturze wykonujemy kilka prób
        for _ in range(iteracje_na_temp):

            # generujemy losowego sąsiada obecnej trasy
            sasiad = losowy_sasiad(trasa, typ_ruchu)
            dl_sasiada = instancja.dlugosc_trasy(sasiad)

            # różnica jakości (nowe - stare)
            delta = dl_sasiada - dlugosc

            # --- 3. Kryterium akceptacji ---
            if delta < 0:
                # lepsza trasa → akceptujemy zawsze
                trasa = sasiad
                dlugosc = dl_sasiada

            else:
                # gorsza trasa → akceptujemy z pewnym prawdopodobieństwem
                prawdopodobienstwo = math.exp(-delta / T)  # klasyczna formuła SA
                if random.random() < prawdopodobienstwo:
                    trasa = sasiad
                    dlugosc = dl_sasiada

        # po przejściu iteracji przy danej temperaturze
        # aktualizujemy najlepsze globalne rozwiązanie
        if dlugosc < najlepsza_dlugosc:
            najlepsza_trasa = trasa[:]
            najlepsza_dlugosc = dlugosc

        # --- 4. Chłodzenie ---
        T *= wspolczynnik_chlodzenia   # zmniejszamy temperaturę 

    # po zakończeniu chłodzenia zwracamy najlepszą trasę i jej długość
    return najlepsza_trasa, najlepsza_dlugosc
