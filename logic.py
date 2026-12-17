from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PLAYER_SIZE, PLAYER_SPEED
from constants import PACKAGE_SIZE, DESTINATION_SIZE, HUD_HEIGHT, BUILDINGS, MAX_PACKAGES
from constants import PACKAGE_SPEED_PENALTY, MIN_PLAYER_SPEED, TRAFFIC_SLOW_PENALTY
from constants import VEHICLE_WIDTH, VEHICLE_HEIGHT, TRAFFIC_SLOW_PENALTY, MAX_LEVEL, LEVEL_SETTINGS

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

def can_pick_up_package(player, package, carried_packages, capacity=MAX_PACKAGES):
    """Return True if the player overlaps a package and has inventory space."""

    # Prevent pickup if the player has reached maximum capacity.
    if len(carried_packages) >= capacity:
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

    # Allow pickup if the player overlaps the package.
    return horizontal_overlap and vertical_overlap

def can_deliver_package(player, package, carried_packages):
    """Return True if the player carries the package and reaches its destination."""

    # Prevent delivery if the player is not carrying this package.
    if package not in carried_packages:
        return False

    # Get the destination assigned to this package.
    destination = package["destination"]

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

    # Allow delivery if the player overlaps the correct destination.
    return horizontal_overlap and vertical_overlap
def calculate_score(deliveries_completed):
    # Each completed delivery is worth 100 points.
    return deliveries_completed * 100

def calculate_delivery_rating(time_remaining, time_limit):
    """Calculate a delivery rating from one to five stars."""

    # Reject invalid delivery time limits.
    if time_limit <= 0:
        raise ValueError("Time limit must be greater than zero")

    # Calculate the percentage of time remaining.
    time_percentage = time_remaining / time_limit

    # Determine the driver's rating.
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

def calculate_player_speed(carried_packages):
    """Calculate movement speed based on the number of carried packages."""

    # Calculate how much speed is lost from carrying packages.
    speed_penalty = len(carried_packages) * PACKAGE_SPEED_PENALTY

    # Subtract the penalty from the player's normal speed.
    speed = PLAYER_SPEED - speed_penalty

    # Prevent the player from moving below the minimum speed.
    return max(MIN_PLAYER_SPEED, speed)

def move_vehicle(vehicle):
    """Move a traffic vehicle and wrap it around the map."""

    # Copy the vehicle to avoid modifying the original dictionary.
    updated_vehicle = vehicle.copy()

    # Move the vehicle horizontally.
    updated_vehicle["x"] += vehicle["speed"]

    # Return the vehicle to the opposite side of the map.
    if updated_vehicle["x"] >= WINDOW_WIDTH:
        updated_vehicle["x"] = -VEHICLE_WIDTH

    elif updated_vehicle["x"] <= -VEHICLE_WIDTH:
        updated_vehicle["x"] = WINDOW_WIDTH

    return updated_vehicle


def collides_with_vehicle(player, vehicle):
    """Return True if the player overlaps a vehicle."""

    horizontal_overlap = (
        player["x"] < vehicle["x"] + VEHICLE_WIDTH
        and player["x"] + PLAYER_SIZE > vehicle["x"]
    )

    vertical_overlap = (
        player["y"] < vehicle["y"] + VEHICLE_HEIGHT
        and player["y"] + PLAYER_SIZE > vehicle["y"]
    )

    return horizontal_overlap and vertical_overlap


def calculate_traffic_speed(carried_packages, slowed):
    """Calculate player speed while accounting for traffic collisions."""

    # Calculate the normal weight-based speed.
    speed = calculate_player_speed(carried_packages)

    # Apply an additional penalty after a traffic collision.
    if slowed:
        speed -= TRAFFIC_SLOW_PENALTY

    # Prevent the player from becoming completely immobile.
    return max(1, speed)

def get_level_settings(level):
    """Return the settings for a valid game level."""

    # Prevent invalid level numbers.
    if level not in LEVEL_SETTINGS:
        raise ValueError("Invalid level")

    # Return a copy to protect the original settings.
    return LEVEL_SETTINGS[level].copy()


def is_level_complete(deliveries_completed, deliveries_required):
    """Check whether the player has completed the current level."""

    return deliveries_completed >= deliveries_required


def is_final_level(level):
    """Check whether the player has reached the final level."""

    return level >= MAX_LEVEL