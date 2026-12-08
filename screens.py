import pygame

from constants import WINDOW_WIDTH


def draw_game_over_screen(screen, score, deliveries_completed):
    # Fill the screen with the same dark navy background.
    screen.fill((23, 47, 79))

    # Create fonts for the game over screen.
    title_font = pygame.font.Font(None, 72)
    info_font = pygame.font.Font(None, 34)
    button_font = pygame.font.Font(None, 30)

    # Create the game over title.
    title_text = title_font.render(
        "GAME OVER",
        True,
        (255, 165, 0)
    )

    # Center the title.
    title_rect = title_text.get_rect(
        center=(WINDOW_WIDTH // 2, 100)
    )

    # Draw the title.
    screen.blit(title_text, title_rect)

    # Create the message explaining why the game ended.
    message_text = info_font.render(
        "Time ran out!",
        True,
        (255, 255, 255)
    )

    message_rect = message_text.get_rect(
        center=(WINDOW_WIDTH // 2, 185)
    )

    screen.blit(message_text, message_rect)

    # Create the final score text.
    score_text = info_font.render(
        f"Final Score: {score}",
        True,
        (255, 255, 255)
    )

    score_rect = score_text.get_rect(
        center=(WINDOW_WIDTH // 2, 245)
    )

    screen.blit(score_text, score_rect)

    # Create the completed deliveries text.
    deliveries_text = info_font.render(
        f"Deliveries Completed: {deliveries_completed}/5",
        True,
        (255, 255, 255)
    )

    deliveries_rect = deliveries_text.get_rect(
        center=(WINDOW_WIDTH // 2, 295)
    )

    screen.blit(deliveries_text, deliveries_rect)

    # Create the restart button.
    restart_button = pygame.Rect(
        WINDOW_WIDTH // 2 - 140,
        385,
        280,
        60
    )

    pygame.draw.rect(
        screen,
        (255, 165, 0),
        restart_button,
        border_radius=15
    )

    # Create restart text.
    restart_text = button_font.render(
        "Press R to Try Again",
        True,
        (20, 35, 55)
    )

    restart_rect = restart_text.get_rect(
        center=restart_button.center
    )

    screen.blit(restart_text, restart_rect)

    # Create quit text.
    quit_text = button_font.render(
        "Press ESC to Quit",
        True,
        (180, 190, 200)
    )

    quit_rect = quit_text.get_rect(
        center=(WINDOW_WIDTH // 2, 500)
    )

    screen.blit(quit_text, quit_rect)

def draw_win_screen(screen, score, deliveries_completed, average_rating):
    # Fill the screen with the same dark navy background.
    screen.fill((23, 47, 79))

    # Create fonts for the win screen.
    title_font = pygame.font.Font(None, 72)
    info_font = pygame.font.Font(None, 34)
    button_font = pygame.font.Font(None, 30)

    # Create the win title.
    title_text = title_font.render(
        "YOU WIN!",
        True,
        (255, 165, 0)
    )

    # Center the title.
    title_rect = title_text.get_rect(
        center=(WINDOW_WIDTH // 2, 100)
    )

    # Draw the title.
    screen.blit(title_text, title_rect)

    # Create the final score text.
    score_text = info_font.render(
        f"Final Score: {score}",
        True,
        (255, 255, 255)
    )

    score_rect = score_text.get_rect(
        center=(WINDOW_WIDTH // 2, 210)
    )

    screen.blit(score_text, score_rect)

    # Create the completed deliveries text.
    deliveries_text = info_font.render(
        f"Deliveries Completed: {deliveries_completed}/5",
        True,
        (255, 255, 255)
    )

    deliveries_rect = deliveries_text.get_rect(
        center=(WINDOW_WIDTH // 2, 260)
    )

    screen.blit(deliveries_text, deliveries_rect)

    # Create the driver rating text.
    rating_text = info_font.render(
        f"Driver Rating: {average_rating}/5",
        True,
        (255, 255, 255)
    )

    rating_rect = rating_text.get_rect(
        center=(WINDOW_WIDTH // 2, 310)
    )

    screen.blit(rating_text, rating_rect)

    # Create the restart button.
    restart_button = pygame.Rect(
        WINDOW_WIDTH // 2 - 140,
        390,
        280,
        60
    )

    pygame.draw.rect(
        screen,
        (255, 165, 0),
        restart_button,
        border_radius=15
    )

    # Create restart text.
    restart_text = button_font.render(
        "Press R to Play Again",
        True,
        (20, 35, 55)
    )

    restart_rect = restart_text.get_rect(
        center=restart_button.center
    )

    screen.blit(restart_text, restart_rect)

    # Create quit text.
    quit_text = button_font.render(
        "Press ESC to Quit",
        True,
        (180, 190, 200)
    )

    quit_rect = quit_text.get_rect(
        center=(WINDOW_WIDTH // 2, 500)
    )

    screen.blit(quit_text, quit_rect)


def draw_start_screen(screen):
    # Fill the screen with a dark navy background.
    screen.fill((23, 47, 79))

    # Create fonts for the title and instructions.
    title_font = pygame.font.Font(None, 72)
    subtitle_font = pygame.font.Font(None, 30)
    instruction_font = pygame.font.Font(None, 28)
    button_font = pygame.font.Font(None, 32)

    # Create the title.
    title_text = title_font.render(
        "DELIVERY DASH",
        True,
        (255, 165, 0)
    )

    # Center the title.
    title_rect = title_text.get_rect(
        center=(WINDOW_WIDTH // 2, 110)
    )

    # Draw the title.
    screen.blit(title_text, title_rect)

    # Create the subtitle.
    subtitle_text = subtitle_font.render(
        "Pick up packages, deliver quickly, and earn a high driver rating!",
        True,
        (255, 255, 255)
    )

    # Center the subtitle.
    subtitle_rect = subtitle_text.get_rect(
        center=(WINDOW_WIDTH // 2, 170)
    )

    # Draw the subtitle.
    screen.blit(subtitle_text, subtitle_rect)

    # Create movement instructions.
    movement_text = instruction_font.render(
        "Move with WASD or Arrow Keys",
        True,
        (220, 220, 220)
    )

    movement_rect = movement_text.get_rect(
        center=(WINDOW_WIDTH // 2, 260)
    )

    screen.blit(movement_text, movement_rect)

    # Create delivery instructions.
    delivery_text = instruction_font.render(
        "Complete 5 deliveries before time runs out",
        True,
        (220, 220, 220)
    )

    delivery_rect = delivery_text.get_rect(
        center=(WINDOW_WIDTH // 2, 300)
    )

    screen.blit(delivery_text, delivery_rect)

    # Draw the start button background.
    start_button = pygame.Rect(
        WINDOW_WIDTH // 2 - 140,
        380,
        280,
        60
    )

    pygame.draw.rect(
        screen,
        (255, 165, 0),
        start_button,
        border_radius=15
    )

    # Create the start button text.
    start_text = button_font.render(
        "Press SPACE to Start",
        True,
        (20, 35, 55)
    )

    start_rect = start_text.get_rect(
        center=start_button.center
    )

    # Draw the start button text.
    screen.blit(start_text, start_rect)

    # Create the quit instruction.
    quit_text = instruction_font.render(
        "Press ESC to Quit",
        True,
        (180, 190, 200)
    )

    quit_rect = quit_text.get_rect(
        center=(WINDOW_WIDTH // 2, 480)
    )

    # Draw the quit instruction.
    screen.blit(quit_text, quit_rect)