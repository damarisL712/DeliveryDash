import pygame
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PLAYER_SIZE, PLAYER_SPEED, PACKAGE_SIZE, MAX_PACKAGES
from constants import TRAFFIC_SPEED, TRAFFIC_SLOW_DURATION, POLICE_TIME_PENALTY, COLLISION_COOLDOWN
from logic import move_player, can_pick_up_package, can_deliver_package, calculate_score
from logic import calculate_average_rating, calculate_delivery_rating, update_time, has_lost, has_won
from logic import calculate_player_speed, move_vehicle, collides_with_vehicle, calculate_traffic_speed
from graphics import draw_player, draw_package, draw_destination, draw_hud, draw_delivery_message
from graphics import draw_city_background, draw_pickup_label, draw_destination_label, draw_vehicle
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


    # Store the moving traffic vehicles.
    starting_vehicles = [
        {"x": 100, "y": 310, "speed": TRAFFIC_SPEED, "type": "traffic", "color": (185, 75, 75)},
        {"x": 900, "y": 365, "speed": -TRAFFIC_SPEED, "type": "traffic", "color": (210, 160, 65)},
        {"x": 500, "y": 535, "speed": TRAFFIC_SPEED, "type": "traffic", "color": (65, 140, 190)},
        {"x": 1000, "y": 590, "speed": -4, "type": "police"}
    ]

    # Create the active vehicles.
    vehicles = [vehicle.copy() for vehicle in starting_vehicles]

    # Track temporary collision penalties.
    slowed_until = 0
    collision_cooldown_until = 0

    # Store each package with its unique ID, pickup location, and destination.
    packages = [
        {
            "id": 1,
            "pickup": {"x": 160, "y": 320},
            "destination": {"x": 990, "y": 550}
        },
        {
            "id": 2,
            "pickup": {"x": 580, "y": 320},
            "destination": {"x": 160, "y": 580}
        },
        {
            "id": 3,
            "pickup": {"x": 990, "y": 320},
            "destination": {"x": 580, "y": 580}
        },
        {
            "id": 4,
            "pickup": {"x": 160, "y": 550},
            "destination": {"x": 990, "y": 580}
        },
        {
            "id": 5,
            "pickup": {"x": 580, "y": 550},
            "destination": {"x": 160, "y": 320}
        }
    ]

    # Store packages that are available for pickup.
    available_packages = packages.copy()

    # Store packages currently carried by the player.
    carried_packages = []

    # Store packages that have been successfully delivered.
    delivered_packages = []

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

                # Reset the player's starting position.
                player = {"x": 375, "y": 200}

                # Reset traffic vehicles and collision penalties.
                vehicles = [vehicle.copy() for vehicle in starting_vehicles]
                slowed_until = 0
                collision_cooldown_until = 0

                # Reset all packages and remove previous pickup times.
                available_packages = []
                for package in packages:
                    package.pop("picked_up_at", None)
                    available_packages.append(package)

                # Reset the player's inventory and completed packages.
                carried_packages = []
                delivered_packages = []

                # Reset deliveries and score.
                deliveries_completed = 0
                score = 0

                # Reset the game timer.
                time_remaining = 90
                last_timer_update = pygame.time.get_ticks()

                # Reset the driver's ratings.
                ratings = []
                average_rating = 0.0

                # Reset the delivery notification.
                delivery_message = ""
                delivery_message_start = 0

                # Reset the game states.
                game_over = False
                game_won = False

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

                # Reset traffic vehicles and collision penalties.
                vehicles = [vehicle.copy() for vehicle in starting_vehicles]
                slowed_until = 0
                collision_cooldown_until = 0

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

        # Get the keys currently being pressed.
        keys = pygame.key.get_pressed()

        # Check whether the traffic slowdown is still active.
        slowed = pygame.time.get_ticks() < slowed_until

        # Calculate speed using package weight and traffic penalties.
        current_speed = calculate_traffic_speed(carried_packages, slowed)

        # Move the player left.
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player = move_player(player, "left", current_speed)

        # Move the player right.
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player = move_player(player, "right", current_speed)

        # Move the player up.
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player = move_player(player, "up", current_speed)

        # Move the player down.
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            player = move_player(player, "down", current_speed)

        # Get the current game time.
        current_time = pygame.time.get_ticks()

        # Move all traffic vehicles.
        vehicles = [move_vehicle(vehicle) for vehicle in vehicles]

        # Check for vehicle collisions.
        for vehicle in vehicles:

            if collides_with_vehicle(player, vehicle) and current_time >= collision_cooldown_until:

                # Prevent repeated penalties every frame.
                collision_cooldown_until = current_time + COLLISION_COOLDOWN

                if vehicle["type"] == "police":

                    # Deduct time after colliding with a police car.
                    time_remaining = update_time(time_remaining, POLICE_TIME_PENALTY)
                    delivery_message = "Police Collision! -5 Seconds"

                else:

                    # Temporarily slow the player after hitting traffic.
                    slowed_until = current_time + TRAFFIC_SLOW_DURATION
                    delivery_message = "Traffic Collision! Slowed Down"

                # Display the collision notification.
                delivery_message_start = current_time

                break

        # Check each available package for pickup.
        for package in available_packages.copy():

            # Check if the player overlaps the package and has inventory space.
            if can_pick_up_package(player, package["pickup"], carried_packages, MAX_PACKAGES):

                # Record when the package was picked up.
                package["picked_up_at"] = pygame.time.get_ticks()

                # Add the package to the player's inventory.
                carried_packages.append(package)

                # Remove the package from the available packages.
                available_packages.remove(package)

        # Check each carried package for delivery.
        for package in carried_packages.copy():

            # Check if the player has reached the package's destination.
            if can_deliver_package(player, package, carried_packages):

                # Remove the package from the player's inventory.
                carried_packages.remove(package)

                # Add the package to the completed deliveries.
                delivered_packages.append(package)

                # Update the number of completed deliveries.
                deliveries_completed = len(delivered_packages)

                # Calculate how long the delivery took.
                delivery_time_used = (pygame.time.get_ticks() - package["picked_up_at"]) // 1000

                # Calculate the remaining delivery time.
                delivery_time_remaining = max(0, delivery_time_limit - delivery_time_used)

                # Calculate and store the delivery rating.
                delivery_rating = calculate_delivery_rating(delivery_time_remaining, delivery_time_limit)
                ratings.append(delivery_rating)

                # Update the average driver rating.
                average_rating = calculate_average_rating(ratings)

                # Update the player's score.
                score = calculate_score(deliveries_completed)

                # Display a successful delivery message.
                delivery_message = f"Package #{package['id']} Delivered!"
                delivery_message_start = pygame.time.get_ticks()

                # Check if all packages have been delivered.
                if has_won(deliveries_completed, len(packages)):
                    game_won = True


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

        # Draw the city background.
        draw_city_background(screen)

        # Draw all available packages and their pickup labels.
        for package in available_packages:
            draw_package(screen, package["pickup"])
            draw_pickup_label(screen, package["pickup"], package["id"])

        # Draw the destinations of all carried packages.
        for package in carried_packages:
            draw_destination(screen, package["destination"])
            draw_destination_label(screen, package["destination"], package["id"])
        
        # Draw all moving vehicles.
        for vehicle in vehicles:
            draw_vehicle(screen, vehicle)

        # Draw the player above the packages and destinations.
        draw_player(screen, player)

        # Update the HUD with the current movement speed.
        slowed = pygame.time.get_ticks() < slowed_until
        current_speed = calculate_traffic_speed(carried_packages, slowed)

        # Draw the HUD with the updated inventory information.
        draw_hud(screen, score, deliveries_completed, time_remaining, average_rating, carried_packages, current_speed)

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