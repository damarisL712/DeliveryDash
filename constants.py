# Expanded window dimensions for the final game.
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800

# Height of the HUD at the top of the screen.
HUD_HEIGHT = 125

# Player size.
PLAYER_SIZE = 30

# Player movement speed.
PLAYER_SPEED = 5

# Package size.
PACKAGE_SIZE = 25

# Delivery destination size.
DESTINATION_SIZE = 40

# Player collision size.
PLAYER_SIZE = 60

# Player sprite size.
PLAYER_SPRITE_WIDTH = 80
PLAYER_SPRITE_HEIGHT = 80

# Building positions and dimensions (x, y, width, height).
BUILDINGS = [
    # Top row of buildings.
    (60, 150, 240, 125),     # Cafe
    (480, 150, 240, 125),    # Market
    (890, 150, 240, 125),    # Bakery

    # Middle row of buildings.
    (60, 410, 240, 100),     # Shop
    (480, 410, 240, 100),    # Restaurant
    (890, 410, 240, 100),    # Office

    # Bottom row of buildings.
    (60, 645, 240, 125),     # Pharmacy
    (480, 645, 240, 125),    # Warehouse
    (890, 645, 240, 125)     # Apartments
]

# Package carrying settings.
MAX_PACKAGES = 3

# Amount of movement speed lost for each carried package.
PACKAGE_SPEED_PENALTY = 1

# Minimum movement speed allowed.
MIN_PLAYER_SPEED = 2