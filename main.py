import pygame
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PLAYER_SIZE, PLAYER_SPEED
from logic import move_player


def main():
    # Start Pygame.
    pygame.init()

    # Create the game window.
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

    # Set the title shown at the top of the window.
    pygame.display.set_caption("Delivery Dash")

    # Create a clock to control how fast the game loop runs.
    clock = pygame.time.Clock()

    # Set the player's starting position.
    player = {"x": 100, "y": 100}

    # Keep the game running until the player closes the window.
    running = True

    while running:
        # Check for events like closing the window.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        # Check which keyboard keys are currently being held down.
        keys = pygame.key.get_pressed()

        # Move the player left with A or the left arrow key.
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player = move_player(player, "left", PLAYER_SPEED)

        # Move the player right with D or the right arrow key.
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player = move_player(player, "right", PLAYER_SPEED)

        # Move the player up with W or the up arrow key.
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player = move_player(player, "up", PLAYER_SPEED)

        # Move the player down with S or the down arrow key.
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            player = move_player(player, "down", PLAYER_SPEED)

        # Fill the screen with a simple background color.
        screen.fill((220, 220, 220))

        # Draw the player as a blue square.
        pygame.draw.rect(
            screen,
            (0, 100, 255),
            (player["x"], player["y"], PLAYER_SIZE, PLAYER_SIZE)
        )

        # Update the display.
        pygame.display.flip()

        # Limit the game to 60 frames per second.
        clock.tick(60)

    # Shut down Pygame cleanly.
    pygame.quit()


if __name__ == "__main__":
    main()