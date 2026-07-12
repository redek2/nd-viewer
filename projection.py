"""Rzutowanie punktów n-wymiarowych na przestrzeń 2D.

To jest docelowy moduł rozszerzenia dla rekurencyjnej projekcji
wymiarów wyższych (N -> N-1 -> ... -> 2) na 2D.
"""

from config import CAMERA_DISTANCE


def project_point(point, scale, offset_x, offset_y):
    """Rzutuje pojedynczy punkt na płaszczyznę 2D.

    Obecna implementacja to prosty rzut ortograficzny - bierze wprost
    pierwsze dwie współrzędne punktu, tak jak w oryginalnym kodzie.
    Tu docelowo trafi rekurencyjna funkcja redukująca wymiar.
    """

    while len(point) > 2:
        depth = point[-1]
        point = point[:-1]
        point = point / (CAMERA_DISTANCE + depth)

    x = point[0]
    y = point[1]

    screen_x = x * scale + offset_x
    screen_y = y * scale + offset_y

    return screen_x, screen_y


def project_points(points, scale, offset):
    """Rzutuje listę punktów na przestrzeń 2D."""
    offset_x, offset_y = offset
    """
    [DEBUG]

    print(points)
    print("\n")
    for point in points:
        print(f"Point: {point}")
    """
    
    return [project_point(point, scale, offset_x, offset_y) for point in points]
