"""Globalne stałe konfiguracyjne aplikacji."""

from defaults import rotation_planes, camera_distance, projection_scale

# Okno
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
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

ROTATION_PLANES = None
SHAPE = "hypercube"

# Projekcja
PROJECTION_SCALE = None
PROJECTION_OFFSET = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
CAMERA_DISTANCE = None

CAPTION = f"{SHAPE} {DIMENSIONS}D"

if ROTATION_PLANES is None:
    ROTATION_PLANES = rotation_planes(DIMENSIONS)

if CAMERA_DISTANCE is None:
    CAMERA_DISTANCE = camera_distance(SHAPE, DIMENSIONS)

if PROJECTION_SCALE is None:
    PROJECTION_SCALE = projection_scale(DIMENSIONS, CAMERA_DISTANCE)
