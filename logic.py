from constants import WINDOW_WIDTH, WINDOW_HEIGHT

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

    # Keep the player inside the left and right boundaries.
    x = max(0, min(x, WINDOW_WIDTH))

    # Keep the player inside the top and bottom boundaries.
    y = max(0, min(y, WINDOW_HEIGHT))

    # Return a new position dictionary.
    return {"x": x, "y": y}