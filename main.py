import pygame

from constants import WINDOW_WIDTH, WINDOW_HEIGHT


def main():
    # Start Pygame.
    pygame.init()

    # Create the game window.
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

    # Set the title shown at the top of the window.
    pygame.display.set_caption("Delivery Dash")

    # Keep the game running until the player closes the window.
    running = True

    while running:
        # Check for events like closing the window.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Fill the screen with a simple background color.
        screen.fill((220, 220, 220))

        # Update the display.
        pygame.display.flip()

    # Shut down Pygame cleanly.
    pygame.quit()


if __name__ == "__main__":
    main()