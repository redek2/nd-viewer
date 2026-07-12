"""Budowanie macierzy rotacji w przestrzeni n-wymiarowej."""

import numpy as np


def rotation_matrix(dimensions, axis_a, axis_b, angle):
    """Zwraca macierz rotacji (dimensions x dimensions) obracającą w płaszczyźnie
    rozpiętej przez osie axis_a i axis_b.

    Jest to uogólnienie oryginalnych, osobno wypisanych macierzy
    rotation_matrix_x/y/z/w/xw - dla dimensions=4 rotation_matrix(4, 0, 1, angle)
    odpowiada oryginalnej rotation_matrix_z, a rotation_matrix(4, 0, 3, angle)
    odpowiada oryginalnej rotation_matrix_xw.
    """
    matrix = np.identity(dimensions)
    cos_a = np.cos(angle)
    sin_a = np.sin(angle)

    matrix[axis_a, axis_a] = cos_a
    matrix[axis_a, axis_b] = -sin_a
    matrix[axis_b, axis_a] = sin_a
    matrix[axis_b, axis_b] = cos_a

    return matrix


def combined_rotation(matrices):
    """Składa listę macierzy rotacji w jedną poprzez mnożenie w podanej kolejności."""
    result = matrices[0]
    for matrix in matrices[1:]:
        result = np.dot(result, matrix)
    return result
