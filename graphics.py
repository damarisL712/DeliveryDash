import pygame
from constants import PLAYER_SIZE, PLAYER_SPRITE_HEIGHT, PLAYER_SPRITE_WIDTH, WINDOW_WIDTH, WINDOW_HEIGHT, HUD_HEIGHT


# Load the player image.
player_image = pygame.image.load(
    "assets/player.png"
)

# Resize the player image so it is easier to see.
player_image = pygame.transform.smoothscale(
    player_image,
    (PLAYER_SPRITE_WIDTH, PLAYER_SPRITE_HEIGHT)
)


# Load the package image.
package_image = pygame.image.load(
    "assets/package.png"
)

# Resize the package image so it fits the game.
package_image = pygame.transform.smoothscale(
    package_image,
    (40, 40)
)

# Load the destination image.
destination_image = pygame.image.load(
    "assets/destination.png"
)

# Resize the destination image.
destination_image = pygame.transform.smoothscale(
    destination_image,
    (50, 50)
)

def draw_player(screen, player):
    # Draw the player sprite at the player's current position.
    screen.blit(
        player_image,
        (player["x"], player["y"])
    )


def draw_package(screen, package):
    # Draw the package sprite at the package location.
    screen.blit(
        package_image,
        (package["x"], package["y"])
    )


def draw_destination(screen, destination):
    # Draw the destination marker.
    screen.blit(
        destination_image,
        (destination["x"], destination["y"])
    )


def format_time(seconds):
    # Convert total seconds into minutes and seconds.
    minutes = seconds // 60
    remaining_seconds = seconds % 60

    # Return the time in MM:SS format.
    return f"{minutes:02}:{remaining_seconds:02}"


def draw_stat_box(screen, x, y, width, height, text, font):
    # Draw the dark rounded box.
    pygame.draw.rect(
        screen,
        (20, 35, 55),
        (x, y, width, height),
        border_radius=16
    )

    # Draw the white border around the box.
    pygame.draw.rect(
        screen,
        (255, 255, 255),
        (x, y, width, height),
        width=3,
        border_radius=16
    )

    # Create the text for the box.
    text_surface = font.render(
        text,
        True,
        (255, 255, 255)
    )

    # Center the text inside the box.
    text_rect = text_surface.get_rect(
        center=(x + width // 2, y + height // 2)
    )

    # Draw the text.
    screen.blit(text_surface, text_rect)


def draw_star_rating(screen, x, y, average_rating):
    # Round the rating to determine how many stars are filled.
    filled_stars = round(average_rating)

    # Draw five rating circles.
    for i in range(5):
        star_x = x + (i * 25)

        # Draw a gold circle for earned stars.
        if i < filled_stars:
            pygame.draw.circle(
                screen,
                (255, 215, 0),
                (star_x, y),
                8
            )

        # Draw a gray circle for unearned stars.
        else:
            pygame.draw.circle(
                screen,
                (100, 110, 125),
                (star_x, y),
                8
            )

def draw_pickup_label(screen, package):
    # Create the font for the pickup label.
    font = pygame.font.Font(None, 24)

    # Create the pickup text.
    label = font.render(
        "PICKUP",
        True,
        (255, 255, 255)
    )

    # Position the label above the package.
    x = package["x"] - 10
    y = package["y"] - 35

    # Draw a dark background behind the label.
    background = pygame.Rect(
        x - 6,
        y - 4,
        label.get_width() + 12,
        label.get_height() + 8
    )

    pygame.draw.rect(
        screen,
        (35, 40, 50),
        background,
        border_radius=8
    )

    # Draw the label.
    screen.blit(label, (x, y))


def draw_destination_label(screen, destination):
    # Create the font for the destination label.
    font = pygame.font.Font(None, 24)

    # Create the destination text.
    label = font.render(
        "DESTINATION",
        True,
        (255, 255, 255)
    )

    # Position the label above the destination marker.
    x = destination["x"] - 35
    y = destination["y"] - 35

    # Draw a dark background behind the label.
    background = pygame.Rect(
        x - 6,
        y - 4,
        label.get_width() + 12,
        label.get_height() + 8
    )

    pygame.draw.rect(
        screen,
        (35, 40, 50),
        background,
        border_radius=8
    )

    # Draw the label.
    screen.blit(label, (x, y))


def draw_hud(screen, score, deliveries_completed, time_remaining, average_rating, carrying):
    # Create fonts for the HUD.
    title_font = pygame.font.Font(None, 36)
    subtitle_font = pygame.font.Font(None, 24)
    box_font = pygame.font.Font(None, 28)

    # Draw the dark HUD background across the entire window.
    pygame.draw.rect(
        screen,
        (23, 47, 79),
        (0, 0, WINDOW_WIDTH, HUD_HEIGHT)
    )

    # Create the game title.
    title_text = title_font.render(
        "Delivery Dash",
        True,
        (255, 255, 255)
    )

    # Draw the title on the left.
    screen.blit(title_text, (20, 12))

    # Create the instruction text.
    subtitle_text = subtitle_font.render(
        "Pick up packages, deliver quickly, and earn a high driver rating!",
        True,
        (255, 255, 255)
    )

    # Draw the instructions beside the title.
    screen.blit(subtitle_text, (250, 20))

    # Draw a line across the entire window.
    pygame.draw.line(
        screen,
        (180, 200, 220),
        (0, 55),
        (WINDOW_WIDTH, 55),
        2
    )

    # Set the position for all stat boxes.
    box_y = 68
    box_height = 45

    # Draw the timer box.
    draw_stat_box(
        screen,
        15,
        box_y,
        250,
        box_height,
        f"Time: {format_time(time_remaining)}",
        box_font
    )

    # Draw the score box.
    draw_stat_box(
        screen,
        275,
        box_y,
        250,
        box_height,
        f"Score: {score}",
        box_font
    )

    # Draw the deliveries box.
    draw_stat_box(
        screen,
        535,
        box_y,
        280,
        box_height,
        f"Deliveries: {deliveries_completed}/5",
        box_font
    )

    # Draw the driver rating box.
    pygame.draw.rect(
        screen,
        (20, 35, 55),
        (825, box_y, 360, box_height),
        border_radius=14
    )

    # Draw the white border around the rating box.
    pygame.draw.rect(
        screen,
        (255, 255, 255),
        (825, box_y, 360, box_height),
        width=3,
        border_radius=14
    )

    # Create the Driver Rating label.
    rating_text = box_font.render(
        "Driver Rating:",
        True,
        (255, 255, 255)
    )

    # Draw the rating label.
    screen.blit(rating_text, (840, box_y + 11))

    # Draw the stars.
    draw_star_rating(
        screen,
        1020,
        box_y + 22,
        average_rating
    )


def draw_delivery_message(screen, message):
    # Create the font for the delivery message.
    font = pygame.font.Font(None, 40)

    # Create the message text.
    message_text = font.render(
        message,
        True,
        (0, 120, 0)
    )

    # Center the delivery message below the HUD.
    message_rect = message_text.get_rect(center=(400, 155))

    # Draw the message.
    screen.blit(message_text, message_rect)

def draw_city_background(screen):
    # Fill the background with grass.
    screen.fill((120, 180, 110))

    # Draw sidewalks for the vertical roads.
    for x in [340, 740]:
        pygame.draw.rect(
            screen,
            (180, 180, 180),
            (x, HUD_HEIGHT, 120, WINDOW_HEIGHT - HUD_HEIGHT)
        )

    # Draw sidewalks for the horizontal roads.
    for y in [290, 515]:
        pygame.draw.rect(
            screen,
            (180, 180, 180),
            (0, y, WINDOW_WIDTH, 120)
        )

    # Draw the two vertical roads.
    for x in [350, 750]:
        pygame.draw.rect(
            screen,
            (70, 70, 70),
            (x, HUD_HEIGHT, 100, WINDOW_HEIGHT - HUD_HEIGHT)
        )

    # Draw the two horizontal roads.
    for y in [300, 525]:
        pygame.draw.rect(
            screen,
            (70, 70, 70),
            (0, y, WINDOW_WIDTH, 100)
        )

    # Draw horizontal road markings.
    for y in [347, 572]:
        for x in range(20, WINDOW_WIDTH - 40, 80):
            pygame.draw.rect(
                screen,
                (240, 220, 80),
                (x, y, 40, 6)
            )

    # Draw vertical road markings.
    for x in [397, 797]:
        for y in range(HUD_HEIGHT + 20, WINDOW_HEIGHT - 40, 80):
            pygame.draw.rect(
                screen,
                (240, 220, 80),
                (x, y, 6, 40)
            )

    # Draw buildings in the top row.
    draw_building(screen, 60, 150, 240, 125, (180, 125, 85), "CAFE")
    draw_building(screen, 480, 150, 240, 125, (110, 150, 190), "MARKET")
    draw_building(screen, 890, 150, 240, 125, (190, 155, 110), "BAKERY")

    # Draw buildings in the middle row.
    draw_building(screen, 60, 410, 240, 100, (175, 135, 115), "SHOP")
    draw_building(screen, 480, 410, 240, 100, (180, 110, 110), "RESTAURANT")
    draw_building(screen, 890, 410, 240, 100, (120, 155, 130), "OFFICE")

    # Draw buildings in the bottom row.
    draw_building(screen, 60, 645, 240, 125, (150, 140, 180), "PHARMACY")
    draw_building(screen, 480, 645, 240, 125, (140, 145, 155), "WAREHOUSE")
    draw_building(screen, 890, 645, 240, 125, (185, 165, 135), "APARTMENTS")

    # Draw trees around the city.
    draw_tree(screen, 10, 180)
    draw_tree(screen, 10, 435)
    draw_tree(screen, 10, 680)
    draw_tree(screen, 1150, 180)
    draw_tree(screen, 1150, 435)
    draw_tree(screen, 1150, 680)

def draw_building(screen, x, y, width, height, color, label=""):
    # Draw the main building.
    pygame.draw.rect(
        screen,
        color,
        (x, y, width, height)
    )

    # Draw the darker roof.
    pygame.draw.rect(
        screen,
        (90, 100, 115),
        (x, y, width, 20)
    )

    # Draw the door.
    pygame.draw.rect(
        screen,
        (90, 70, 60),
        (x + width // 2 - 10, y + height - 30, 20, 30)
    )

    # Draw the windows.
    pygame.draw.rect(
        screen,
        (120, 200, 235),
        (x + 15, y + 35, 25, 25)
    )

    pygame.draw.rect(
        screen,
        (120, 200, 235),
        (x + width - 40, y + 35, 25, 25)
    )

    # Draw a building label if one was provided.
    if label != "":
        font = pygame.font.Font(None, 24)

        label_text = font.render(
            label,
            True,
            (255, 255, 255)
        )

        label_rect = label_text.get_rect(
            center=(x + width // 2, y + height // 2)
        )

        screen.blit(label_text, label_rect)


def draw_tree(screen, x, y):
    # Draw the tree trunk.
    pygame.draw.rect(
        screen,
        (110, 75, 40),
        (x + 12, y + 25, 10, 20)
    )

    # Draw the tree leaves.
    pygame.draw.circle(
        screen,
        (50, 140, 60),
        (x + 17, y + 20),
        20
    )

def draw_building_label(screen, text, x, y):
    # Create a font for building labels.
    font = pygame.font.Font(None, 24)

    # Create the label text.
    label = font.render(
        text,
        True,
        (255, 255, 255)
    )

    # Draw a dark background behind the label.
    background = pygame.Rect(
        x - 8,
        y - 4,
        label.get_width() + 16,
        label.get_height() + 8
    )

    pygame.draw.rect(
        screen,
        (35, 40, 50),
        background,
        border_radius=8
    )

    # Draw the text on top.
    screen.blit(label, (x, y))