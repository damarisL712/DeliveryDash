from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PLAYER_SIZE, PLAYER_SPEED
from constants import PACKAGE_SIZE, DESTINATION_SIZE, HUD_HEIGHT, BUILDINGS

def move_player(position, direction, speed):
    # Copy the current x and y position so the original dictionary is not changed.
    x = position["x"]
    y = position["y"]

    # Change the x or y position based on the direction.
    if direction == "right":
        x += speed
    elif direction == "left":
        x -= speed
    elif direction == "up":
        y -= speed
    elif direction == "down":
        y += speed

    # Keep the entire player inside the left and right boundaries.
    x = max(0, min(x, WINDOW_WIDTH - PLAYER_SIZE))

    # Keep the player below the HUD and inside the bottom boundary.
    y = max(HUD_HEIGHT, min(y, WINDOW_HEIGHT - PLAYER_SIZE))

    # Store the player's attempted new position.
    new_position = {"x": x, "y": y}

    # Prevent movement if the new position overlaps a building.
    if collides_with_building(new_position):
        return position.copy()

    # Allow movement if there is no collision.
    return new_position

def collides_with_building(position):
    """Return True if the player overlaps any building."""

    # Check every building in the city.
    for building in BUILDINGS:
        x, y, width, height = building

        # Check whether the player overlaps the building horizontally.
        horizontal_overlap = (
            position["x"] < x + width
            and position["x"] + PLAYER_SIZE > x
        )

        # Check whether the player overlaps the building vertically.
        vertical_overlap = (
            position["y"] < y + height
            and position["y"] + PLAYER_SIZE > y
        )

        # A collision occurs when both overlaps are true.
        if horizontal_overlap and vertical_overlap:
            return True

    # No building collisions were found.
    return False

def can_pick_up_package(player, package, carrying):
    # Do not allow another pickup if the player already has a package.
    if carrying:
        return False

    # Check whether the player overlaps the package horizontally.
    horizontal_overlap = (
        player["x"] < package["x"] + PACKAGE_SIZE
        and player["x"] + PLAYER_SIZE > package["x"]
    )

    # Check whether the player overlaps the package vertically.
    vertical_overlap = (
        player["y"] < package["y"] + PACKAGE_SIZE
        and player["y"] + PLAYER_SIZE > package["y"]
    )

    # Pickup is allowed when the player overlaps the package.
    return horizontal_overlap and vertical_overlap

def can_deliver_package(player, destination, carrying):
    # The player cannot deliver anything without carrying a package.
    if not carrying:
        return False

    # Check whether the player overlaps the destination horizontally.
    horizontal_overlap = (
        player["x"] < destination["x"] + DESTINATION_SIZE
        and player["x"] + PLAYER_SIZE > destination["x"]
    )

    # Check whether the player overlaps the destination vertically.
    vertical_overlap = (
        player["y"] < destination["y"] + DESTINATION_SIZE
        and player["y"] + PLAYER_SIZE > destination["y"]
    )

    # Delivery is allowed when the player overlaps the destination.
    return horizontal_overlap and vertical_overlap

def calculate_score(deliveries_completed):
    # Each completed delivery is worth 100 points.
    return deliveries_completed * 100

def calculate_delivery_rating(time_remaining, time_limit):
    # Find what percentage of the delivery time is still remaining.
    time_percentage = time_remaining / time_limit

    # Give more stars for faster deliveries.
    if time_percentage >= 0.80:
        return 5
    elif time_percentage >= 0.60:
        return 4
    elif time_percentage >= 0.40:
        return 3
    elif time_percentage >= 0.20:
        return 2
    else:
        return 1

def calculate_average_rating(ratings):
    # Return 0 if there are no delivery ratings yet.
    if len(ratings) == 0:
        return 0.0

    # Calculate the average rating.
    average = sum(ratings) / len(ratings)

    # Round the result to two decimal places.
    return round(average, 2)

def update_time(time_remaining, time_passed):
    # Subtract the amount of time that has passed.
    new_time = time_remaining - time_passed

    # Do not allow the timer to go below zero.
    if new_time < 0:
        return 0

    # Return the updated time.
    return new_time

def has_won(deliveries_completed, deliveries_required):
    # The player wins after completing the required number of deliveries.
    return deliveries_completed >= deliveries_required


def has_lost(time_remaining):
    # The player loses when the timer reaches zero or below.
    return time_remaining <= 0