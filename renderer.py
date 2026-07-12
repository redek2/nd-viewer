"""Rysowanie zawartości na ekranie pygame."""

import pygame


def draw_background(screen, color):
    screen.fill(color)


def draw_edges(screen, projected_points, edges, color):
    for i, j in edges:
        pygame.draw.line(screen, color, projected_points[i], projected_points[j])


def draw_fps(screen, font, fps, color, position=(20, 20)):
    fps_surface = font.render(str(int(fps)), True, color)
    screen.blit(fps_surface, position)
