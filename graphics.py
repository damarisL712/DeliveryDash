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