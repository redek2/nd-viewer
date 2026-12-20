"""Generowanie wierzchołków i krawędzi hipersześcianu o dowolnej liczbie wymiarów."""

import itertools

import numpy as np


def generate_vertices(dimensions):
    """Zwraca listę wierzchołków hipersześcianu (wszystkie kombinacje +-1).

    Kolejność jest tożsama z oryginalną, ręcznie wypisaną listą punktów
    dla dimensions=4.
    """
    return [np.array(coords) for coords in itertools.product([1, -1], repeat=dimensions)]


def generate_edges(vertices):
    """Zwraca listę krawędzi (par indeksów) łączących wierzchołki różniące się
    dokładnie jedną współrzędną."""
    edges = []
    for i in range(len(vertices)):
        for j in range(i + 1, len(vertices)):
            diff = np.count_nonzero(vertices[i] != vertices[j])
            if diff == 1:
                edges.append((i, j))
    return edges

def generate(dim):
    """Zwraca parę (wierzchołki, krawędzie) hipersześcianu o zadanej liczbie wymiarów.

    Łączy generate_vertices i generate_edges w jeden kontrakt zgodny
    z rejestrem kształtów (shapes.py).
    """
    vertices = generate_vertices(dim)
    edges = generate_edges(vertices)
    return (vertices, edges)