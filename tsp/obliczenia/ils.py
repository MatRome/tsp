import random
from sasiedztwa import optymalizacja_2opt


def dlugosc_trasy(instancja, trasa):
    return instancja.dlugosc_trasy(trasa)


def najblizszy_sasiad(instancja, start=0):
    liczba_miast = instancja.liczba_miast
    nieodwiedzone = list(range(liczba_miast))
    trasa = [start]
    nieodwiedzone.remove(start)

    while nieodwiedzone:
        ostatnie = trasa[-1]
        nastepne = min(
            nieodwiedzone,
            key=lambda m: instancja.macierz_odleglosci[ostatnie][m]
        )
        trasa.append(nastepne)
        nieodwiedzone.remove(nastepne)

    return trasa


def lokalne_przeszukiwanie_2opt(instancja, trasa):
    poprawa = True
    najlepsza_trasa = trasa

    while poprawa:
        poprawa = False
        for i in range(len(trasa)):
            for j in range(i + 2, len(trasa)):
                nowa_trasa = optymalizacja_2opt(najlepsza_trasa, i, j)
                if dlugosc_trasy(instancja, nowa_trasa) < dlugosc_trasy(instancja, najlepsza_trasa):
                    najlepsza_trasa = nowa_trasa
                    poprawa = True
                    break
            if poprawa:
                break

    return najlepsza_trasa


def perturbacja(trasa, liczba_zamian=5):
    nowa_trasa = trasa.copy()
    for _ in range(liczba_zamian):
        i, j = random.sample(range(len(trasa)), 2)
        nowa_trasa[i], nowa_trasa[j] = nowa_trasa[j], nowa_trasa[i]
    return nowa_trasa


def ILS(instancja, liczba_iteracji=200):
    najlepsza_trasa = None
    najlepsza_dlugosc = float("inf")

    # kilka startów NN
    for start in range(min(5, instancja.liczba_miast)):
        trasa = najblizszy_sasiad(instancja, start)
        trasa = lokalne_przeszukiwanie_2opt(instancja, trasa)

        dl = dlugosc_trasy(instancja, trasa)
        if dl < najlepsza_dlugosc:
            najlepsza_trasa = trasa
            najlepsza_dlugosc = dl

    aktualna_trasa = najlepsza_trasa

    for _ in range(liczba_iteracji):

        nowa_trasa = perturbacja(aktualna_trasa, liczba_zamian=4)
        nowa_trasa = lokalne_przeszukiwanie_2opt(instancja, nowa_trasa)

        nowa_dlugosc = dlugosc_trasy(instancja, nowa_trasa)

        if nowa_dlugosc < najlepsza_dlugosc:
            najlepsza_trasa = nowa_trasa
            najlepsza_dlugosc = nowa_dlugosc
            aktualna_trasa = nowa_trasa
        else:
            aktualna_trasa = najlepsza_trasa

    return najlepsza_trasa, najlepsza_dlugosc
