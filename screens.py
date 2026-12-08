import pygame


import pygame

from constants import WINDOW_WIDTH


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

    # Find the horizontal center of the game window.
    center_x = WINDOW_WIDTH // 2

    # Center each line of text.
    title_rect = title_text.get_rect(center=(center_x, 170))
    reason_rect = reason_text.get_rect(center=(center_x, 250))
    score_rect = score_text.get_rect(center=(center_x, 310))
    deliveries_rect = deliveries_text.get_rect(center=(center_x, 360))
    restart_rect = restart_text.get_rect(center=(center_x, 440))
    quit_rect = quit_text.get_rect(center=(center_x, 490))

    # Draw all text using the centered positions.
    screen.blit(title_text, title_rect)
    screen.blit(reason_text, reason_rect)
    screen.blit(score_text, score_rect)
    screen.blit(deliveries_text, deliveries_rect)
    screen.blit(restart_text, restart_rect)
    screen.blit(quit_text, quit_rect)

def draw_win_screen(screen, score):
    # Fill the screen with a dark background.
    screen.fill((40, 40, 40))

    # Create fonts.
    title_font = pygame.font.Font(None, 64)
    text_font = pygame.font.Font(None, 36)

    # Create the win screen text.
    title_text = title_font.render(
        "YOU WIN!",
        True,
        (255, 255, 255)
    )

    score_text = text_font.render(
        f"Final Score: {score}",
        True,
        (255, 255, 255)
    )

    restart_text = text_font.render(
        "Press R to Restart",
        True,
        (255, 255, 255)
    )

    quit_text = text_font.render(
        "Press ESC to Quit",
        True,
        (255, 255, 255)
    )

    # Find the horizontal center of the game window.
    center_x = WINDOW_WIDTH // 2

    # Center the text.
    title_rect = title_text.get_rect(center=(center_x, 190))
    score_rect = score_text.get_rect(center=(center_x, 290))
    restart_rect = restart_text.get_rect(center=(center_x, 400))
    quit_rect = quit_text.get_rect(center=(center_x, 450))

    # Draw the text.
    screen.blit(title_text, title_rect)
    screen.blit(score_text, score_rect)
    screen.blit(restart_text, restart_rect)
    screen.blit(quit_text, quit_rect)


def draw_start_screen(screen):
    # Fill the screen with a dark background.
    screen.fill((40, 40, 40))

    # Create fonts.
    title_font = pygame.font.Font(None, 72)
    text_font = pygame.font.Font(None, 36)

    # Create the title text.
    title_text = title_font.render(
        "DELIVERY DASH",
        True,
        (255, 255, 255)
    )

    # Create the instructions.
    controls_text = text_font.render(
        "Use WASD or Arrow Keys to Move",
        True,
        (255, 255, 255)
    )

    goal_text = text_font.render(
        "Complete 5 Deliveries Before Time Runs Out",
        True,
        (255, 255, 255)
    )

    start_text = text_font.render(
        "Press SPACE to Start",
        True,
        (255, 255, 255)
    )

    quit_text = text_font.render(
        "Press ESC to Quit",
        True,
        (255, 255, 255)
    )

    # Find the center of the window.
    center_x = WINDOW_WIDTH // 2

    # Center each line.
    title_rect = title_text.get_rect(center=(center_x, 160))
    controls_rect = controls_text.get_rect(center=(center_x, 280))
    goal_rect = goal_text.get_rect(center=(center_x, 330))
    start_rect = start_text.get_rect(center=(center_x, 430))
    quit_rect = quit_text.get_rect(center=(center_x, 480))

    # Draw the text.
    screen.blit(title_text, title_rect)
    screen.blit(controls_text, controls_rect)
    screen.blit(goal_text, goal_rect)
    screen.blit(start_text, start_rect)
    screen.blit(quit_text, quit_rect)