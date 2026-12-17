import pygame
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PLAYER_SIZE, PLAYER_SPEED, PACKAGE_SIZE
from logic import move_player, can_pick_up_package, can_deliver_package, calculate_score, calculate_average_rating, calculate_delivery_rating, update_time, has_lost, has_won
from graphics import draw_player, draw_package, draw_destination, draw_hud, draw_delivery_message, draw_city_background, draw_pickup_label, draw_destination_label
from screens import draw_start_screen, draw_game_over_screen, draw_win_screen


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
    player = {"x": 375, "y": 200}

    # Store the package pickup locations around the expanded city.
    package_locations = [
        {"x": 160, "y": 320},   # Cafe
        {"x": 580, "y": 320},   # Market
        {"x": 990, "y": 320},   # Bakery
        {"x": 160, "y": 550},   # Shop
        {"x": 580, "y": 550}    # Restaurant
    ]

    # Store the delivery destinations around the expanded city.
    destination_locations = [
        {"x": 990, "y": 550},   # Office
        {"x": 160, "y": 600},   # Pharmacy
        {"x": 580, "y": 600},   # Warehouse
        {"x": 990, "y": 600},   # Apartments
        {"x": 160, "y": 320}    # Cafe
    ]

    # Start with the first delivery.
    current_delivery = 0

    # Set the first package and destination.
    package = package_locations[current_delivery]
    destination = destination_locations[current_delivery]

    # The player starts without a package.
    carrying = False

    # The package starts available for pickup.
    package_available = True

    # Track how many deliveries have been completed.
    deliveries_completed = 0

    # Start the player's score at zero.
    score = 0

    # Start the game with 90 seconds.
    time_remaining = 90

    # Remember when the timer was last updated.
    last_timer_update = pygame.time.get_ticks()

    # Keep the game running until the player closes the window.
    running = True

    # Track whether the game is over.
    game_over = False

    # Track whether the player has won.
    game_won = False

    # Store the star rating earned for each delivery.
    ratings = []

    # Start the overall driver rating at zero.
    average_rating = 0.0

    # Each delivery starts with 30 seconds for rating purposes.
    delivery_time_limit = 30

    # Remember when the current delivery started.
    delivery_start_time = pygame.time.get_ticks()

    # Track whether the game has started.
    game_started = False

    # Store the current delivery notification message.
    delivery_message = ""

    # Store when the notification started.
    delivery_message_start = 0

    while running:
        # Check for events like closing the window.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Show the start screen before gameplay begins.
        if not game_started:
            draw_start_screen(screen)
            pygame.display.flip()

            # Check which keys are being pressed.
            keys = pygame.key.get_pressed()

            # Start the game with SPACE.
            if keys[pygame.K_SPACE]:
                game_started = True

                # Start the game timer when gameplay begins.
                last_timer_update = pygame.time.get_ticks()

                # Start timing the first delivery.
                delivery_start_time = pygame.time.get_ticks()

            # Quit the game with ESC.
            if keys[pygame.K_ESCAPE]:
                running = False

            # Skip normal gameplay until SPACE is pressed.
            continue

        if game_over:
            # Draw the Game Over screen.
            draw_game_over_screen(screen, score, deliveries_completed)
            pygame.display.flip()

            # Check which keys are being pressed.
            keys = pygame.key.get_pressed()

            # Quit the game with ESC.
            if keys[pygame.K_ESCAPE]:
                running = False

            # Restart the game with R.
            if keys[pygame.K_r]:
                # Reset the player position.
                player = {"x": 375, "y": 200}

                # Start again with the first delivery.
                current_delivery = 0
                package = package_locations[current_delivery]
                destination = destination_locations[current_delivery]

                # Reset package state.
                carrying = False
                package_available = True

                # Reset progress.
                deliveries_completed = 0
                score = 0

                # Reset the timer.
                time_remaining = 90
                last_timer_update = pygame.time.get_ticks()

                # Reset the delivery ratings.
                ratings = []
                average_rating = 0.0

                # Restart the individual delivery timer.
                delivery_start_time = pygame.time.get_ticks()

                # Leave the Game Over screen.
                game_over = False

            # Skip normal gameplay while the Game Over screen is active.
            continue

        # Show the win screen after all five deliveries are completed.
        if game_won:
            draw_win_screen(screen, score, deliveries_completed, average_rating)
            pygame.display.flip()

            keys = pygame.key.get_pressed()

            # Quit the game with ESC.
            if keys[pygame.K_ESCAPE]:
                running = False

            # Restart the game with R.
            if keys[pygame.K_r]:
                player = {"x": 375, "y": 200}

                current_delivery = 0
                package = package_locations[current_delivery]
                destination = destination_locations[current_delivery]

                carrying = False
                package_available = True

                deliveries_completed = 0
                score = 0

                time_remaining = 90
                last_timer_update = pygame.time.get_ticks()

                # Reset the delivery ratings.
                ratings = []
                average_rating = 0.0

                # Restart the individual delivery timer.
                delivery_start_time = pygame.time.get_ticks()

                game_won = False
                game_over = False

            # Skip normal gameplay while the win screen is active.
            continue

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

        # Check whether the player can pick up the package.
        if package_available and can_pick_up_package(player, package, carrying):
            carrying = True
            package_available = False

        # Check whether the player can deliver the package.
        if can_deliver_package(player, destination, carrying):
            # The player is no longer carrying the package.
            carrying = False

            # Increase the completed delivery count.
            deliveries_completed += 1

            # Find how many seconds were used for this delivery.
            delivery_time_used = (pygame.time.get_ticks() - delivery_start_time) // 1000

            # Find how much of the 30-second delivery time remains.
            delivery_time_remaining = max(0, delivery_time_limit - delivery_time_used)

            # Calculate the star rating for this delivery.
            delivery_rating = calculate_delivery_rating(
                delivery_time_remaining,
                delivery_time_limit
            )

            # Save this delivery's rating.
            ratings.append(delivery_rating)

            # Calculate the player's overall driver rating.
            average_rating = calculate_average_rating(ratings)

            # Update the score based on completed deliveries.
            score = calculate_score(deliveries_completed)

            # Show a delivery complete message.
            delivery_message = "Delivery Complete!"

            # Remember when the message started.
            delivery_message_start = pygame.time.get_ticks()

            # Check whether the player has completed all required deliveries.
            if has_won(deliveries_completed, 5):
                game_won = True

            # Move to the next delivery if there are still deliveries remaining.
            if deliveries_completed < 5:
                current_delivery += 1

                # Set the next package and destination.
                package = package_locations[current_delivery]
                destination = destination_locations[current_delivery]

                # Start timing the new delivery.
                delivery_start_time = pygame.time.get_ticks()

                # Make the next package available for pickup.
                package_available = True
            
        ##------ Timer ------##

        # Get the current Pygame time in milliseconds.
        current_time = pygame.time.get_ticks()

        # Subtract one second after 1000 milliseconds have passed.
        if current_time - last_timer_update >= 1000:
            time_remaining = update_time(time_remaining, 1)
            last_timer_update = current_time

        # Show the game over screen until the player restarts or quits.
        if has_lost(time_remaining):
            game_over = True

        # Draw the city play area.
        draw_city_background(screen)

        # Draw the player
        draw_player(screen, player)

        # Draw the active package and its pickup label.
        if package_available:
            draw_package(screen, package)
            draw_pickup_label(screen, package)

        # Draw the active destination and its label.
        draw_destination(screen, destination)
        draw_destination_label(screen, destination)

        # Draw the player's score and delivery progress.
        draw_hud(screen, score, deliveries_completed, time_remaining, average_rating, carrying)

        # Show the delivery message for two seconds.
        if delivery_message != "":
            current_message_time = pygame.time.get_ticks()

            if current_message_time - delivery_message_start < 2000:
                draw_delivery_message(screen, delivery_message)
            else:
                delivery_message = ""

        # Update the display.
        pygame.display.flip()

        # Limit the game to 60 frames per second.
        clock.tick(60)

    # Shut down Pygame cleanly.
    pygame.quit()


if __name__ == "__main__":
    main()