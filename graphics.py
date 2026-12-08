import pygame
from constants import PLAYER_SIZE, PLAYER_SPRITE_HEIGHT, PLAYER_SPRITE_WIDTH


# Load the player image.
player_image = pygame.image.load(
    "assets/player.png"
)

# Resize the player image so it is easier to see.
player_image = pygame.transform.smoothscale(
    player_image,
    (PLAYER_SPRITE_WIDTH, PLAYER_SPRITE_HEIGHT)
)


# Load the package image.
package_image = pygame.image.load(
    "assets/package.png"
)

# Resize the package image so it fits the game.
package_image = pygame.transform.smoothscale(
    package_image,
    (40, 40)
)

def draw_player(screen, player):
    # Draw the player sprite at the player's current position.
    screen.blit(
        player_image,
        (player["x"], player["y"])
    )


def draw_package(screen, package):
    # Draw the package sprite at the package location.
    screen.blit(
        package_image,
        (package["x"], package["y"])
    )


def draw_destination(screen, destination):
    # Draw the delivery destination as a green square.
    pygame.draw.rect(
        screen,
        (0, 180, 80),
        (destination["x"], destination["y"], 40, 40)
    )


def draw_hud(screen, score, deliveries_completed, time_remaining, average_rating, carrying):
    # Create the font used for the game information.
    font = pygame.font.Font(None, 32)

    # Create the score text.
    score_text = font.render(
        f"Score: {score}",
        True,
        (0, 0, 0)
    )

    # Create the delivery progress text.
    deliveries_text = font.render(
        f"Deliveries: {deliveries_completed}/5",
        True,
        (0, 0, 0)
    )

    # Create the timer text.
    timer_text = font.render(
        f"Time: {time_remaining}",
        True,
        (0, 0, 0)
    )

    # Create the driver rating text.
    rating_text = font.render(
        f"Rating: {average_rating}/5",
        True,
        (0, 0, 0)
    )

    # Show whether the player is currently carrying a package.
    if carrying:
        carrying_text = font.render(
            "Package: Carrying",
            True,
            (0, 0, 0)
        )
    else:
        carrying_text = font.render(
            "Package: None",
            True,
            (0, 0, 0)
        )

    # Draw the timer.
    screen.blit(timer_text, (20, 20))

    # Draw the score near the top-left corner.
    screen.blit(score_text, (180, 20))

    # Draw the delivery count beside the score.
    screen.blit(deliveries_text, (340, 20))

    # Draw the driver's average rating on the HUD.
    screen.blit(rating_text, (570, 20))

    # Draw the current package status.
    screen.blit(carrying_text, (20, 55))

def draw_delivery_message(screen, message):
    # Create the font for the delivery message.
    font = pygame.font.Font(None, 40)

    # Create the message text.
    message_text = font.render(
        message,
        True,
        (0, 120, 0)
    )

    # Center the message near the top-middle of the screen.
    message_rect = message_text.get_rect(center=(400, 100))

    # Draw the message.
    screen.blit(message_text, message_rect)

def draw_city_background(screen):
    # Fill the background with grass.
    screen.fill((120, 180, 110))

    # Draw a horizontal road across the city.
    pygame.draw.rect(
        screen,
        (70, 70, 70),
        (0, 230, 800, 140)
    )

    # Draw a vertical road through the city.
    pygame.draw.rect(
        screen,
        (70, 70, 70),
        (330, 0, 140, 600)
    )

    # Draw sidewalks beside the horizontal road.
    pygame.draw.rect(
        screen,
        (180, 180, 180),
        (0, 210, 800, 20)
    )

    pygame.draw.rect(
        screen,
        (180, 180, 180),
        (0, 370, 800, 20)
    )

    # Draw sidewalks beside the vertical road.
    pygame.draw.rect(
        screen,
        (180, 180, 180),
        (310, 0, 20, 600)
    )

    pygame.draw.rect(
        screen,
        (180, 180, 180),
        (470, 0, 20, 600)
    )

    # Draw road lane markings.
    for x in range(20, 800, 80):
        pygame.draw.rect(
            screen,
            (240, 220, 80),
            (x, 295, 40, 6)
        )

    for y in range(20, 600, 80):
        pygame.draw.rect(
            screen,
            (240, 220, 80),
            (397, y, 6, 40)
        )


    # Draw buildings around the city.
    draw_building(screen, 40, 40, 180, 140)
    draw_building(screen, 540, 40, 180, 140)
    draw_building(screen, 40, 420, 180, 140)
    draw_building(screen, 540, 420, 180, 140)

    # Draw trees around the map.
    draw_tree(screen, 250, 60)
    draw_tree(screen, 500, 80)
    draw_tree(screen, 250, 460)
    draw_tree(screen, 500, 470)

def draw_building(screen, x, y, width, height):
    # Draw the main building.
    pygame.draw.rect(
        screen,
        (150, 160, 175),
        (x, y, width, height)
    )

    # Draw the darker roof.
    pygame.draw.rect(
        screen,
        (100, 110, 125),
        (x, y, width, 20)
    )

    # Draw the door.
    pygame.draw.rect(
        screen,
        (90, 70, 60),
        (x + width // 2 - 10, y + height - 30, 20, 30)
    )

    # Draw windows.
    pygame.draw.rect(
        screen,
        (100, 190, 230),
        (x + 15, y + 35, 25, 25)
    )

    pygame.draw.rect(
        screen,
        (100, 190, 230),
        (x + width - 40, y + 35, 25, 25)
    )


def draw_tree(screen, x, y):
    # Draw the tree trunk.
    pygame.draw.rect(
        screen,
        (110, 75, 40),
        (x + 12, y + 25, 10, 20)
    )

    # Draw the tree leaves.
    pygame.draw.circle(
        screen,
        (50, 140, 60),
        (x + 17, y + 20),
        20
    )