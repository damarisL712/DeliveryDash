import pygame

from constants import WINDOW_WIDTH


def draw_game_over_screen(screen, score, deliveries_completed):
    """Display the game-over screen and the player's final statistics."""

    # Fill the screen with a dark navy background.
    screen.fill((23, 47, 79))

    # Create fonts.
    title_font = pygame.font.Font(None, 72)
    info_font = pygame.font.Font(None, 34)
    button_font = pygame.font.Font(None, 30)

    # Display the game-over title.
    title_text = title_font.render("GAME OVER", True, (255, 165, 0))
    title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 150))
    screen.blit(title_text, title_rect)

    # Explain why the game ended.
    message_text = info_font.render("Time ran out!", True, (255, 255, 255))
    message_rect = message_text.get_rect(center=(WINDOW_WIDTH // 2, 235))
    screen.blit(message_text, message_rect)

    # Display the final score.
    score_text = info_font.render(f"Final Score: {score}", True, (255, 255, 255))
    score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, 315))
    screen.blit(score_text, score_rect)

    # Display total deliveries across all levels.
    deliveries_text = info_font.render(f"Deliveries Completed: {deliveries_completed}/15", True, (255, 255, 255))
    deliveries_rect = deliveries_text.get_rect(center=(WINDOW_WIDTH // 2, 365))
    screen.blit(deliveries_text, deliveries_rect)

    # Draw the restart button.
    restart_button = pygame.Rect(WINDOW_WIDTH // 2 - 160, 460, 320, 60)
    pygame.draw.rect(screen, (255, 165, 0), restart_button, border_radius=15)

    # Display restart instructions.
    restart_text = button_font.render("Press R to Try Again", True, (20, 35, 55))
    restart_rect = restart_text.get_rect(center=restart_button.center)
    screen.blit(restart_text, restart_rect)

    # Display quit instructions.
    quit_text = button_font.render("Press ESC to Quit", True, (180, 190, 200))
    quit_rect = quit_text.get_rect(center=(WINDOW_WIDTH // 2, 580))
    screen.blit(quit_text, quit_rect)


def draw_win_screen(screen, score, deliveries_completed, average_rating):
    """Display the victory screen after completing all three levels."""

    # Fill the screen with a dark navy background.
    screen.fill((23, 47, 79))

    # Create fonts.
    title_font = pygame.font.Font(None, 72)
    info_font = pygame.font.Font(None, 34)
    button_font = pygame.font.Font(None, 30)

    # Display the victory title.
    title_text = title_font.render("YOU WIN!", True, (255, 165, 0))
    title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 150))
    screen.blit(title_text, title_rect)

    # Congratulate the player.
    message_text = info_font.render("Congratulations! You completed all three levels!", True, (255, 255, 255))
    message_rect = message_text.get_rect(center=(WINDOW_WIDTH // 2, 235))
    screen.blit(message_text, message_rect)

    # Display the final score.
    score_text = info_font.render(f"Final Score: {score}", True, (255, 255, 255))
    score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, 315))
    screen.blit(score_text, score_rect)

    # Display total completed deliveries.
    deliveries_text = info_font.render(f"Deliveries Completed: {deliveries_completed}/15", True, (255, 255, 255))
    deliveries_rect = deliveries_text.get_rect(center=(WINDOW_WIDTH // 2, 365))
    screen.blit(deliveries_text, deliveries_rect)

    # Display the average driver rating.
    rating_text = info_font.render(f"Driver Rating: {average_rating:.2f}/5", True, (255, 215, 0))
    rating_rect = rating_text.get_rect(center=(WINDOW_WIDTH // 2, 415))
    screen.blit(rating_text, rating_rect)

    # Draw the restart button.
    restart_button = pygame.Rect(WINDOW_WIDTH // 2 - 160, 500, 320, 60)
    pygame.draw.rect(screen, (255, 165, 0), restart_button, border_radius=15)

    # Display restart instructions.
    restart_text = button_font.render("Press R to Play Again", True, (20, 35, 55))
    restart_rect = restart_text.get_rect(center=restart_button.center)
    screen.blit(restart_text, restart_rect)

    # Display quit instructions.
    quit_text = button_font.render("Press ESC to Quit", True, (180, 190, 200))
    quit_rect = quit_text.get_rect(center=(WINDOW_WIDTH // 2, 620))
    screen.blit(quit_text, quit_rect)


def draw_start_screen(screen):
    """Display the game title, controls, objectives, and gameplay instructions."""

    # Fill the screen with a dark navy background.
    screen.fill((23, 47, 79))

    # Create fonts.
    title_font = pygame.font.Font(None, 72)
    subtitle_font = pygame.font.Font(None, 30)
    instruction_font = pygame.font.Font(None, 28)
    button_font = pygame.font.Font(None, 32)

    # Display the game title.
    title_text = title_font.render("DELIVERY DASH", True, (255, 165, 0))
    title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 90))
    screen.blit(title_text, title_rect)

    # Display the game subtitle.
    subtitle_text = subtitle_font.render("Pick up packages, deliver quickly, and earn a high driver rating!", True, (255, 255, 255))
    subtitle_rect = subtitle_text.get_rect(center=(WINDOW_WIDTH // 2, 150))
    screen.blit(subtitle_text, subtitle_rect)

    # Display the instructions heading.
    heading_text = subtitle_font.render("HOW TO PLAY", True, (255, 165, 0))
    heading_rect = heading_text.get_rect(center=(WINDOW_WIDTH // 2, 215))
    screen.blit(heading_text, heading_rect)

    # Store the gameplay instructions.
    instructions = [
        "Move with WASD or Arrow Keys.",
        "Complete 5 deliveries per level across 3 levels.",
        "Match numbered packages to their corresponding destinations.",
        "Carry multiple packages, but remember that extra weight slows you down.",
        "Navigate around buildings and avoid moving traffic.",
        "Traffic collisions temporarily reduce your movement speed.",
        "Police collisions deduct 5 seconds from your timer.",
        "Complete all 15 deliveries before the level timers expire!"
    ]

    # Display each instruction with consistent spacing.
    y_position = 260

    for instruction in instructions:
        instruction_text = instruction_font.render(instruction, True, (220, 220, 220))
        instruction_rect = instruction_text.get_rect(center=(WINDOW_WIDTH // 2, y_position))
        screen.blit(instruction_text, instruction_rect)

        y_position += 35

    # Draw the start button.
    start_button = pygame.Rect(WINDOW_WIDTH // 2 - 160, 580, 320, 60)
    pygame.draw.rect(screen, (255, 165, 0), start_button, border_radius=15)

    # Display start instructions.
    start_text = button_font.render("Press SPACE to Start", True, (20, 35, 55))
    start_rect = start_text.get_rect(center=start_button.center)
    screen.blit(start_text, start_rect)

    # Display quit instructions.
    quit_text = instruction_font.render("Press ESC to Quit", True, (180, 190, 200))
    quit_rect = quit_text.get_rect(center=(WINDOW_WIDTH // 2, 690))
    screen.blit(quit_text, quit_rect)