"""Rejestr kształtów aplikacji.

Mapuje nazwy kształtów na funkcje generujące, zwracające parę
(wierzchołki, krawędzie). Dodanie nowego kształtu wymaga tylko wpisu
w rejestrze _SHAPES, bez zmian w app.py.
"""

from hypercube import generate

_SHAPES = {
    "hypercube": generate,
}

def generate_shape(name, dim):
    if name not in _SHAPES:
        available = ", ".join(_SHAPES.keys())
        raise ValueError(f"Nieznany kształt: {name}. Wybierz z listy: {available}")

    return _SHAPES[name](dim)