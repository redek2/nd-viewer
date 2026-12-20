import itertools
import math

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

def camera_distance(shape, dim):
    _RADIUS_FUNCS = {
        "hypercube": lambda dim: math.sqrt(dim),
        "hypersphere": lambda dim: 1.0,
    }

    if shape not in _RADIUS_FUNCS:
        available = ", ".join(_RADIUS_FUNCS.keys())
        raise ValueError(f"Nieznany kształt: {shape}. Dostępne: {available}")

    radius = _RADIUS_FUNCS[shape](dim)
    return radius + 1.0

def projection_scale(dim, camera_dist, target=111):
    """Zwraca domyślną skalę projekcji dla zadanej liczby wymiarów.

    Reguła: target * camera_dist ** (dim - 2). Każda redukcja wymiaru
    w rzucie perspektywicznym dzieli przez ~camera_dist, więc skala musi
    rosnąć wykładniczo, aby obraz zachował stały rozmiar na ekranie
    niezależnie od wymiaru.

    Dla dim < 2: ValueError.
    """
    if dim < 2:
        raise ValueError("Proszę wybrać minimum dwa wymiary")

    return target * camera_dist ** (dim - 2)
