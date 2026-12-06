import pygame
from constants import PLAYER_SIZE


def draw_player(screen, player):
    # Draw the player as a temporary blue square.
    pygame.draw.rect(
        screen,
        (0, 100, 255),
        (player["x"], player["y"], PLAYER_SIZE, PLAYER_SIZE)
    )


def draw_package(screen, package):
    # Draw the package as a yellow square.
    pygame.draw.rect(
        screen,
        (255, 200, 0),
        (package["x"], package["y"], 25, 25)
    )


def draw_destination(screen, destination):
    # Draw the delivery destination as a green square.
    pygame.draw.rect(
        screen,
        (0, 180, 80),
        (destination["x"], destination["y"], 40, 40)
    )