import pygame


def draw_game_over_screen(screen, score, deliveries_completed):
    # Fill the screen with a dark background.
    screen.fill((40, 40, 40))

    # Create fonts for the title and smaller text.
    title_font = pygame.font.Font(None, 64)
    text_font = pygame.font.Font(None, 36)

    # Create the game over title.
    title_text = title_font.render(
        "GAME OVER",
        True,
        (255, 255, 255)
    )

    # Create the reason text.
    reason_text = text_font.render(
        "Time ran out!",
        True,
        (255, 255, 255)
    )

    # Create the score text.
    score_text = text_font.render(
        f"Score: {score}",
        True,
        (255, 255, 255)
    )

    # Create the delivery progress text.
    deliveries_text = text_font.render(
        f"Deliveries: {deliveries_completed}/5",
        True,
        (255, 255, 255)
    )

    # Create the restart instruction.
    restart_text = text_font.render(
        "Press R to Restart",
        True,
        (255, 255, 255)
    )

    # Create the quit instruction.
    quit_text = text_font.render(
        "Press ESC to Quit",
        True,
        (255, 255, 255)
    )

    # Draw everything near the center of the screen.
    screen.blit(title_text, (250, 150))
    screen.blit(reason_text, (300, 230))
    screen.blit(score_text, (320, 290))
    screen.blit(deliveries_text, (270, 340))
    screen.blit(restart_text, (260, 420))
    screen.blit(quit_text, (275, 470))