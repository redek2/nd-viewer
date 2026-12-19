import itertools

def rotation_planes(dim) -> list[tuple[int, int]]:
    """
    Zwraca domyślne płaszczyzny obrotu dla zadanej liczby wymiarów.

    Dla 2–3 wymiarów: wszystkie pary osi (a, b) z a < b, w kolejności rosnącej.
    Dla 4+ wymiarów: gwiazda — oś 0 połączona z każdą pozostałą osią.
    Dla dim < 2: ValueError.
    """
    if (dim < 2):
        raise ValueError("Prosze wybrać minimum dwa wymiary")
    elif (dim <= 3):
        return list(itertools.combinations(range(dim), 2))
    elif (dim >= 4):
        return [(0, b) for b in range(1, dim)]