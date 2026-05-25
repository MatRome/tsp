import pandas as pd
import numpy as np
import random

"""
===============================================================
    Moduł: instancja_tsp.py

    Ten moduł odpowiada za wczytywanie instacji z excela,
    obsługuje NA (zamienia przekątne na 0) i poprawnie deklaruje nagłówki.
   Pomocnicze funkcje:
   - def dlugosc_trasy(trasa) - oblicza długość trasy całkowitej na podstawie macierzy odległości.
   Sumuje odległości pomiędzy kolejnymi miastami w podanej trasie,
   a następnie dodaje powrót z ostatniego miasta do miasta początkowego, dzięki czemu trasa tworzy zamknięty cykl.
   - def losowa_trasa(liczba_miast) - generuje losową permutację miast jako trasę startową.
   Służy jako trasa startowa np. w SA, IHC, GA i Tabu Search.
===============================================================
"""


class InstancjaTSP:
    def __init__(self, sciezka_pliku: str):
        dane = pd.read_excel(sciezka_pliku, header=0, index_col=0) # obługa nagłówków
        self.macierz_odleglosci = dane.values.astype(float) # zamiana NA na przekątnej na 0
        self.macierz_odleglosci = np.nan_to_num(self.macierz_odleglosci, nan=0.0)
        self.liczba_miast = self.macierz_odleglosci.shape[0] # liczba wierszy to liczba miast


    def dlugosc_trasy(self, trasa: list) -> float:

        suma = 0.0 # zmienna przechowująca sumę długości trasy, float dla wszystkich odcinków
        for i in range(len(trasa) - 1):  # przechodzimy po parach kolejnych miast
            miasto_a = trasa[i]  # bieżące miasto
            miasto_b = trasa[i + 1]  # kolejne miasto
            suma += float(self.macierz_odleglosci[miasto_a, miasto_b]) # dodajemy odległość A-B do sumy

        # dodanie powrotu z ostatniego miasta do pierwszego (cykl Hamiltona)
        suma += float(self.macierz_odleglosci[trasa[-1], trasa[0]])
        return suma    # zwracamy całkowitą długość trasy


def losowa_trasa(liczba_miast: int) -> list:

    trasa = list(range(liczba_miast))      # lista miast: [0, 1, ..., n-1]
    random.shuffle(trasa)                  # losowe przetasowanie elementów
    return trasa                          
