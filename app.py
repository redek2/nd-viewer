"""Główna pętla aplikacji spinająca poszczególne moduły w całość."""

import pygame

import config
from hypercube import generate_vertices, generate_edges
from rotation import rotation_matrix, combined_rotation
from projection import project_points
from renderer import draw_background, draw_edges, draw_fps


class TesseractApp:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        pygame.display.set_caption(config.CAPTION)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(config.FONT_NAME, config.FONT_SIZE)

        self.vertices = generate_vertices(config.DIMENSIONS)
        self.edges = generate_edges(self.vertices)

        self.angle = 0
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self):
        self.angle += config.ROTATION_SPEED

    def build_rotation_matrix(self):
        matrices = [
            rotation_matrix(config.DIMENSIONS, axis_a, axis_b, self.angle)
            for axis_a, axis_b in config.ROTATION_PLANES
        ]
        return combined_rotation(matrices)

    def render(self):
        draw_background(self.screen, config.BACKGROUND_COLOR)

        rotation = self.build_rotation_matrix()
        rotated_vertices = [rotation.dot(vertex) for vertex in self.vertices]
        projected_points = project_points(
            rotated_vertices, config.PROJECTION_SCALE, config.PROJECTION_OFFSET
        )

        draw_edges(self.screen, projected_points, self.edges, config.LINE_COLOR)
        draw_fps(self.screen, self.font, self.clock.get_fps(), config.FPS_COLOR)

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(config.FPS)

        pygame.quit()
