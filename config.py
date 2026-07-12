"""Globalne stałe konfiguracyjne aplikacji."""

# Okno
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
CAPTION = "Tesseract"
FPS = 60

# Czcionka
FONT_NAME = "arial"
FONT_SIZE = 16

# Kolory
BACKGROUND_COLOR = "black"
LINE_COLOR = "white"
FPS_COLOR = "yellow"

# Geometria
DIMENSIONS = 4
ROTATION_SPEED = 0.01

# Płaszczyzny obrotu (pary indeksów osi), w kolejności składania macierzy.
# Odpowiada oryginalnemu: dot(rotation_matrix_z, rotation_matrix_xw)

#ROTATION_PLANES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9)]
#ROTATION_PLANES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
ROTATION_PLANES = [(0, 1), (0, 2), (2, 3), (1, 3)]     # 4D
#ROTATION_PLANES = [(0, 1), (0, 2), (1, 2)]             # 3D
#ROTATION_PLANES = [(0, 1)]                             # 2D

# Projekcja
PROJECTION_SCALE = 1000 # 2D - 200; 3D - 400; 4D - 1000
PROJECTION_OFFSET = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
CAMERA_DISTANCE = 3.0