import time
import statistics

from instancja_tsp import InstancjaTSP
from najblizszy_sasiad import najblizszy_sasiad
from wspinaczka_wielostartowa import wspinaczka_wielostartowa
from wyzarzanie import wyzarzanie
from tabu import tabu_search
from genetyczny import algorytm_genetyczny
from ils import ILS
from usprawnienie1 import usprawnienie1
from usprawnienie2 import usprawnienie2


# ============================================================
#   Narzędzia do statystyk
# ============================================================
def inicjalizuj_statystyki():
    return {
        "dlugosci": [],
        "najlepsza_dlugosc": float("inf"),
        "najlepsza_trasa": None,
        "najlepsze_parametry": None,
        "najlepszy_czas": float("inf")
    }



def aktualizuj_statystyki(stat, dlugosc, trasa, parametry, czas):
    stat["dlugosci"].append(dlugosc)

    if (dlugosc < stat["najlepsza_dlugosc"]) or (
        dlugosc == stat["najlepsza_dlugosc"] and czas < stat["najlepszy_czas"]
    ):
        stat["najlepsza_dlugosc"] = dlugosc
        stat["najlepsza_trasa"] = trasa
        stat["najlepsze_parametry"] = parametry
        stat["najlepszy_czas"] = czas



def wypisz_statystyki(stat):
    print("\n========== PODSUMOWANIE ==========")
    print(f"MIN = {min(stat['dlugosci']):.1f}")
    print(f"AVG = {statistics.mean(stat['dlugosci']):.1f}")
    print(f"MAX = {max(stat['dlugosci']):.1f}")

    print("\nNajlepsza konfiguracja:")
    print(stat["najlepsze_parametry"])

    print("\nNajlepsza trasa:")
    print(stat["najlepsza_trasa"])
    print("=================================\n")


# ============================================================
#   NAJBLIŻSZY SĄSIAD – KLASYCZNY
# ============================================================
def test_nn(instancja):
    print("\n################### NAJBLIŻSZY SĄSIAD (KLASYCZNY) ###################")

    n = instancja.liczba_miast
    miasta_startowe = range(n)

    stat = inicjalizuj_statystyki()

    for start in miasta_startowe:
        t0 = time.perf_counter()
        trasa, dlugosc = najblizszy_sasiad(instancja, start)
        czas = time.perf_counter() - t0

        aktualizuj_statystyki(
            stat,
            dlugosc,
            trasa,
            f"start={start}, czas={czas:.4f}s",
            czas
        )

        print(f"start={start:3d} | dl={dlugosc:8.1f} | czas={czas:6.4f}s")

    wypisz_statystyki(stat)



# ============================================================
#   WSPINACZKA WIELOSTARTOWA – TESTY
# ============================================================
def test_ihc(instancja):
    print("\n################ WSPINACZKA WIELOSTARTOWA ################")

    stat = inicjalizuj_statystyki()

    typy_ruchu = ["zamiana", "wstawianie", "2opt"]

    for typ_ruchu in typy_ruchu:

        print(f"\n--- Ruch sąsiedztwa: {typ_ruchu} ---")

        for liczba_startow in [40, 80, 120, 160]:
            for maks_bez_poprawy in [400, 800, 1200, 1600]:

                dlugosci = []
                czasy = []
                najlepsza_trasa = None
                najlepsza_dl = float("inf")

                # ---- 5 uruchomień tej samej konfiguracji ----
                for _ in range(5):
                    start_czas = time.perf_counter()

                    trasa, dlugosc = wspinaczka_wielostartowa(
                        instancja,
                        liczba_iteracji=liczba_startow,
                        typ_ruchu=typ_ruchu,
                        maks_bez_poprawy=maks_bez_poprawy
                    )

                    czas = time.perf_counter() - start_czas

                    dlugosci.append(dlugosc)
                    czasy.append(czas)

                    if dlugosc < najlepsza_dl:
                        najlepsza_dl = dlugosc
                        najlepsza_trasa = trasa

                min_dl = min(dlugosci)
                avg_dl = sum(dlugosci) / len(dlugosci)
                max_dl = max(dlugosci)
                avg_czas = sum(czasy) / len(czasy)

                aktualizuj_statystyki(
                    stat,
                    min_dl,
                    najlepsza_trasa,
                    f"ruch={typ_ruchu}, starty={liczba_startow}, maks_bez={maks_bez_poprawy}, avg_czas={avg_czas:.3f}s",
                    avg_czas
                )

                print(
                    f"ruch={typ_ruchu:10s} | "
                    f"starty={liczba_startow:3d}, "
                    f"maks_bez={maks_bez_poprawy:4d} | "
                    f"MIN={min_dl:9.1f} | "
                    f"AVG={avg_dl:9.1f} | "
                    f"MAX={max_dl:9.1f} | "
                    f"czas={avg_czas:7.3f}s"
                )

    wypisz_statystyki(stat)

# ============================================================
#   SYMULOWANE WYŻARZANIE
# ============================================================
def test_sa(instancja):
    print("\n################ SYMULOWANE WYŻARZANIE ################")

    stat = inicjalizuj_statystyki()

    typy_ruchu = ["zamiana", "wstawianie", "2opt"]

    for typ_ruchu in typy_ruchu:

        print(f"\n--- Ruch sąsiedztwa: {typ_ruchu} ---")

        for temperatura in [500, 1000, 2000, 4000]:
            for alfa in [0.995, 0.998, 0.999, 0.9995]:

                dlugosci = []
                czasy = []
                najlepsza_trasa = None
                najlepsza_dl = float("inf")

                # ---- 5 uruchomień dla tej samej konfiguracji ----
                for _ in range(5):
                    start_czas = time.perf_counter()

                    trasa, dlugosc = wyzarzanie(
                        instancja,
                        typ_ruchu=typ_ruchu,
                        temperatura_poczatkowa=temperatura,
                        wspolczynnik_chlodzenia=alfa,
                        iteracje_na_temp=200,
                        temperatura_minimalna=0.0001
                    )

                    czas = time.perf_counter() - start_czas

                    dlugosci.append(dlugosc)
                    czasy.append(czas)

                    if dlugosc < najlepsza_dl:
                        najlepsza_dl = dlugosc
                        najlepsza_trasa = trasa

                min_dl = min(dlugosci)
                avg_dl = sum(dlugosci) / len(dlugosci)
                max_dl = max(dlugosci)
                avg_czas = sum(czasy) / len(czasy)

                aktualizuj_statystyki(
                    stat,
                    min_dl,
                    najlepsza_trasa,
                    f"ruch={typ_ruchu}, T0={temperatura}, alfa={alfa}, avg_czas={avg_czas:.3f}s",
                    avg_czas
                )

                print(
                    f"ruch={typ_ruchu:10s} | "
                    f"T0={temperatura:4d}, "
                    f"alfa={alfa:.4f} | "
                    f"MIN={min_dl:9.1f} | "
                    f"AVG={avg_dl:9.1f} | "
                    f"MAX={max_dl:9.1f} | "
                    f"czas={avg_czas:7.3f}s"
                )

    wypisz_statystyki(stat)

# ============================================================
#   TABU SEARCH
# ============================================================
def test_ts(instancja):
    print("\n###################### TABU SEARCH ######################")

    stat = inicjalizuj_statystyki()

    typy_ruchu = ["zamiana", "wstawianie", "2opt"]

    for typ_ruchu in typy_ruchu:

        print(f"\n--- Ruch sąsiedztwa: {typ_ruchu} ---")

        for dlugosc_tabu in [30, 60, 90, 150]:
            for iteracje in [300, 500, 800, 1200]:

                dlugosci = []
                czasy = []

                najlepsza_trasa = None
                najlepsza_dlugosc = float("inf")

                # --- 5 uruchomień ---
                for _ in range(5):

                    start = time.perf_counter()

                    trasa, dlugosc = tabu_search(
                        instancja,
                        liczba_iteracji=iteracje,
                        dlugosc_listy_tabu=dlugosc_tabu,
                        typ_ruchu=typ_ruchu
                    )

                    czas = time.perf_counter() - start

                    dlugosci.append(dlugosc)
                    czasy.append(czas)

                    if dlugosc < najlepsza_dlugosc:
                        najlepsza_dlugosc = dlugosc
                        najlepsza_trasa = trasa

                min_dl = min(dlugosci)
                avg_dl = sum(dlugosci) / len(dlugosci)
                max_dl = max(dlugosci)
                avg_czas = sum(czasy) / len(czasy)

                aktualizuj_statystyki(
                    stat,
                    min_dl,
                    najlepsza_trasa,
                    f"ruch={typ_ruchu}, tabu={dlugosc_tabu}, iter={iteracje}",
                    avg_czas
                )

                print(
                    f"ruch={typ_ruchu:10s} | "
                    f"tabu={dlugosc_tabu:3d}, iter={iteracje:3d} | "
                    f"MIN={min_dl:9.1f}  AVG={avg_dl:9.1f}  MAX={max_dl:9.1f} | "
                    f"czas={avg_czas:6.3f}s"
                )

    wypisz_statystyki(stat)
# ============================================================
#   ALGORYTM GENETYCZNY
# ============================================================
def test_ga(instancja):
    print("\n################### ALGORYTM GENETYCZNY ###################")

    stat = inicjalizuj_statystyki()

    rozmiary_pop = [40, 80, 120, 160]
    mutacje = [0.05, 0.1, 0.2, 0.3]
    selekcje = ["turniej", "ruletka", "ranking"]
    krzyzowania = ["OX", "PMX", "CX"]
    typy_mutacji = ["zamiana", "wstawianie", "2opt"]

    for selekcja in selekcje:
        for krzyzowanie in krzyzowania:
            for typ_mut in typy_mutacji:

                print(f"\n--- selekcja={selekcja}, krzyzowanie={krzyzowanie}, mutacja={typ_mut} ---")

                for populacja in rozmiary_pop:
                    for p_mut in mutacje:

                        dlugosci = []
                        czasy = []
                        najlepsza_trasa = None
                        najlepsza_dl = float("inf")

                        for _ in range(5):

                            start = time.perf_counter()

                            trasa, dlugosc = algorytm_genetyczny(
                                instancja,
                                rozmiar_populacji=populacja,
                                liczba_pokolen=300,
                                prawd_krzyzowania=0.9,
                                prawd_mutacji=p_mut,
                                metoda_selekcji=selekcja,
                                metoda_krzyzowania=krzyzowanie,
                                typ_mutacji=typ_mut
                            )

                            czas = time.perf_counter() - start

                            dlugosci.append(dlugosc)
                            czasy.append(czas)

                            if dlugosc < najlepsza_dl:
                                najlepsza_dl = dlugosc
                                najlepsza_trasa = trasa

                        min_dl = min(dlugosci)
                        avg_dl = statistics.mean(dlugosci)
                        max_dl = max(dlugosci)
                        avg_czas = statistics.mean(czasy)

                        aktualizuj_statystyki(
                            stat,
                            min_dl,
                            najlepsza_trasa,
                            f"pop={populacja}, p_mut={p_mut}, sel={selekcja}, cross={krzyzowanie}, mut={typ_mut}",
                            avg_czas
                        )

                        print(
                            f"pop={populacja:3d}, p_mut={p_mut:.2f} | "
                            f"MIN={min_dl:8.1f}  "
                            f"AVG={avg_dl:8.1f}  "
                            f"MAX={max_dl:8.1f}  "
                            f"czas={avg_czas:6.3f}s"
                        )

    wypisz_statystyki(stat)

# ============================================================
#   USPRAWNIENIE 1: ADAPTACYJNE CHŁODZENIE W SYMULOWANYM WYŻARZANIU
# ============================================================
def test_usprawnienie1(instancja):
    print("\n################ SYMULOWANE WYŻARZANIE ################")

    stat = inicjalizuj_statystyki()

    typy_ruchu = ["zamiana", "wstawianie", "2opt"]

    for typ_ruchu in typy_ruchu:

        print(f"\n--- Ruch sąsiedztwa: {typ_ruchu} ---")

        for temperatura in [500, 1000, 2000, 4000]:
            for alfa in [0.995, 0.998, 0.999, 0.9995]:

                dlugosci = []
                czasy = []
                najlepsza_trasa = None
                najlepsza_dl = float("inf")

                # ---- 5 uruchomień dla tej samej konfiguracji ----
                for _ in range(5):
                    start_czas = time.perf_counter()

                    trasa, dlugosc = usprawnienie1(
                        instancja,
                        typ_ruchu=typ_ruchu,
                        temperatura_poczatkowa=temperatura,
                        wspolczynnik_chlodzenia=alfa,
                        iteracje_na_temp=200,
                        temperatura_minimalna=0.0001
                    )

                    czas = time.perf_counter() - start_czas

                    dlugosci.append(dlugosc)
                    czasy.append(czas)

                    if dlugosc < najlepsza_dl:
                        najlepsza_dl = dlugosc
                        najlepsza_trasa = trasa

                min_dl = min(dlugosci)
                avg_dl = sum(dlugosci) / len(dlugosci)
                max_dl = max(dlugosci)
                avg_czas = sum(czasy) / len(czasy)

                aktualizuj_statystyki(
                    stat,
                    min_dl,
                    najlepsza_trasa,
                    f"ruch={typ_ruchu}, T0={temperatura}, alfa={alfa}, avg_czas={avg_czas:.3f}s",
                    avg_czas
                )

                print(
                    f"ruch={typ_ruchu:10s} | "
                    f"T0={temperatura:4d}, "
                    f"alfa={alfa:.4f} | "
                    f"MIN={min_dl:9.1f} | "
                    f"AVG={avg_dl:9.1f} | "
                    f"MAX={max_dl:9.1f} | "
                    f"czas={avg_czas:7.3f}s"
                )

    wypisz_statystyki(stat)

# ============================================================
#   NAJBLIŻSZY SĄSIAD + 2OPT (USPRAWNIENIE2)
# ============================================================
def test_usprawnienie2(instancja):
    print("\n################### NAJBLIŻSZY SĄSIAD + 2OPT ###################")

    n = instancja.liczba_miast
    miasta_startowe = range(n)

    stat = inicjalizuj_statystyki()

    for start in miasta_startowe:
        t0 = time.perf_counter()

        trasa, dlugosc = usprawnienie2(instancja, start)

        czas = time.perf_counter() - t0

        aktualizuj_statystyki(
            stat,
            dlugosc,
            trasa,
            f"start={start}, czas={czas:.4f}s",
            czas
        )

        print(f"start={start:3d} | dl={dlugosc:8.1f} | czas={czas:6.4f}s")

    wypisz_statystyki(stat)

# ============================================================
#   ILS( NN + 2-opt )
# ============================================================

def test_ils(instancja):
    print("\n################ ILS( NN + 2-opt ) ################")

    stat = inicjalizuj_statystyki()

    for iteracje in [50, 100, 200, 400]:

        dlugosci = []
        czasy = []
        najlepsza_trasa = None
        najlepsza_dl = float("inf")

        # ---- 5 uruchomień dla tej samej konfiguracji ----
        for _ in range(5):
            start_czas = time.perf_counter()

            trasa, dlugosc = ILS(
                instancja,
                liczba_iteracji=iteracje
            )

            czas = time.perf_counter() - start_czas

            dlugosci.append(dlugosc)
            czasy.append(czas)

            if dlugosc < najlepsza_dl:
                najlepsza_dl = dlugosc
                najlepsza_trasa = trasa

        min_dl = min(dlugosci)
        avg_dl = sum(dlugosci) / len(dlugosci)
        max_dl = max(dlugosci)
        avg_czas = sum(czasy) / len(czasy)

        aktualizuj_statystyki(
            stat,
            min_dl,
            najlepsza_trasa,
            f"iteracje={iteracje}, avg_czas={avg_czas:.3f}s",
            avg_czas
        )

        print(
            f"iteracje={iteracje:4d} | "
            f"MIN={min_dl:9.1f} | "
            f"AVG={avg_dl:9.1f} | "
            f"MAX={max_dl:9.1f} | "
            f"czas={avg_czas:7.3f}s"
        )

    wypisz_statystyki(stat)

# ============================================================
#   MAIN
# ============================================================
def main():
    print("\n=========== WYBÓR ALGORYTMU ===========\n")
    print("1 - Najbliższy sąsiad")
    print("2 - Wspinaczka wielostartowa")
    print("3 - Symulowane wyżarzanie")
    print("4 - Tabu Search")
    print("5 - Algorytm genetyczny")
    print("6 - ILS( NN + 2-opt )")
    print("7 - Usprawnienie 1: Symulowane wyżarzanie z adaptacyjnym chłodzeniem")
    print("8 - Usprawnienie 2: Najbliższy sąsiad + 2OPT")
    
    wybor = input("Wybierz algorytm: ")

    instancje = [
        ("TSP_48", InstancjaTSP("../dane/Dane_TSP_48.xlsx")),
        ("TSP_76", InstancjaTSP("../dane/Dane_TSP_76.xlsx")),
        ("TSP_127", InstancjaTSP("../dane/Dane_TSP_127.xlsx")),
    ]

    for nazwa, instancja in instancje:
        print("\n=================================================")
        print(f"INSTANCJA: {nazwa}")
        print("=================================================")

        if wybor == "1":
            test_nn(instancja)
        elif wybor == "2":
            test_ihc(instancja)
        elif wybor == "3":
            test_sa(instancja)
        elif wybor == "4":
            test_ts(instancja)
        elif wybor == "5":
            test_ga(instancja)
        elif wybor == "6":
            test_ils(instancja)
        elif wybor == "7":
            test_usprawnienie1(instancja)
        elif wybor == "8":
            test_usprawnienie2(instancja)
        else:
            print("Niepoprawny wybór.")
            return


if __name__ == "__main__":
    main()
