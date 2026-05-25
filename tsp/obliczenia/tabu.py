import random
from sasiedztwa import zamien_miasta, wstaw_miasto, optymalizacja_2opt


def tabu_search(instancja,
                liczba_iteracji=500,
                dlugosc_listy_tabu=20,
                typ_ruchu="zamiana",
                max_bez_poprawy=100):

    n = instancja.liczba_miast

    aktualna_trasa = list(range(n))
    random.shuffle(aktualna_trasa)

    aktualna_dl = instancja.dlugosc_trasy(aktualna_trasa)

    najlepsza_trasa = aktualna_trasa[:]
    najlepsza_dl = aktualna_dl

    tabu = {}  # ruch -> licznik

    bez_poprawy = 0

    for _ in range(liczba_iteracji):

        najlepszy_sasiad = None
        najlepsza_dl_sasiada = float("inf")
        najlepszy_ruch = None

        for i in range(n):
            for j in range(i + 1, n):

                if typ_ruchu == "zamiana":
                    sasiad = zamien_miasta(aktualna_trasa, i, j)
                    a, b = aktualna_trasa[i], aktualna_trasa[j]
                    ruch = ("zamiana", min(a, b), max(a, b))

                elif typ_ruchu == "wstawianie":
                    sasiad = wstaw_miasto(aktualna_trasa, i, j)
                    a = aktualna_trasa[i]
                    ruch = ("wstawianie", a, j)

                elif typ_ruchu == "2opt":
                    sasiad = optymalizacja_2opt(aktualna_trasa, i, j)
                    a = aktualna_trasa[i - 1]
                    b = aktualna_trasa[i]
                    c = aktualna_trasa[j]
                    d = aktualna_trasa[(j + 1) % n]
                    ruch = ("2opt", tuple(sorted((a, b))), tuple(sorted((c, d))))

                else:
                    raise ValueError("Nieznany typ ruchu")

                dl_sasiada = instancja.dlugosc_trasy(sasiad)

                if ruch in tabu and dl_sasiada >= najlepsza_dl:
                    continue

                if dl_sasiada < najlepsza_dl_sasiada:
                    najlepszy_sasiad = sasiad
                    najlepsza_dl_sasiada = dl_sasiada
                    najlepszy_ruch = ruch

        if najlepszy_sasiad is None:
            break

        aktualna_trasa = najlepszy_sasiad
        aktualna_dl = najlepsza_dl_sasiada

        if aktualna_dl < najlepsza_dl:
            najlepsza_dl = aktualna_dl
            najlepsza_trasa = aktualna_trasa[:]
            bez_poprawy = 0
        else:
            bez_poprawy += 1

        # aktualizacja tabu
        for r in list(tabu):
            tabu[r] -= 1
            if tabu[r] <= 0:
                del tabu[r]

        tabu[najlepszy_ruch] = dlugosc_listy_tabu

        if bez_poprawy >= max_bez_poprawy:
            break

    return najlepsza_trasa, najlepsza_dl
