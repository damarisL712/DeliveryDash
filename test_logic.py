from logic import move_player
from logic import can_pick_up_package
from logic import can_deliver_package
from logic import calculate_score
from logic import calculate_delivery_rating
from logic import calculate_average_rating
from logic import update_time
from logic import has_won
from logic import has_lost
from logic import collides_with_building
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PLAYER_SIZE, HUD_HEIGHT


##------ Player movement ------#

def test_move_player_right():
    # Start the player on an open road.
    position = {"x": 375, "y": 200}

    result = move_player(position, "right", 5)

    assert result == {"x": 380, "y": 200}


def test_move_player_left():
    # Start the player on an open road.
    position = {"x": 375, "y": 200}

    result = move_player(position, "left", 5)

    assert result == {"x": 370, "y": 200}


def test_move_player_up():
    # Start the player on an open road.
    position = {"x": 375, "y": 200}

    result = move_player(position, "up", 5)

    assert result == {"x": 375, "y": 195}


def test_move_player_down():
    # Start the player on an open road.
    position = {"x": 375, "y": 200}

    result = move_player(position, "down", 5)

    assert result == {"x": 375, "y": 205}
    
##------ Boundary Test ------##

def test_player_cannot_move_past_left_boundary():
    # Start at the left edge of a horizontal road.
    position = {"x": 0, "y": 320}

    result = move_player(position, "left", 5)

    assert result == {"x": 0, "y": 320}


def test_player_cannot_move_past_top_boundary():
    # Start directly below the HUD on a vertical road.
    position = {"x": 375, "y": HUD_HEIGHT}

    result = move_player(position, "up", 5)

    assert result == {"x": 375, "y": HUD_HEIGHT}


def test_player_cannot_move_past_right_boundary():
    # Start at the right edge of a horizontal road.
    position = {"x": WINDOW_WIDTH - PLAYER_SIZE, "y": 320}

    result = move_player(position, "right", 5)

    assert result == {"x": WINDOW_WIDTH - PLAYER_SIZE, "y": 320}


def test_player_cannot_move_past_bottom_boundary():
    # Start at the bottom edge of a vertical road.
    position = {"x": 375, "y": WINDOW_HEIGHT - PLAYER_SIZE}

    result = move_player(position, "down", 5)

    assert result == {"x": 375, "y": WINDOW_HEIGHT - PLAYER_SIZE}


#------ edge case ------##

def test_player_cannot_move_past_bottom_boundary():
    # Start the player at the farthest valid bottom position.
    position = {"x": 100, "y": WINDOW_HEIGHT - PLAYER_SIZE}

    # Try to move farther down.
    result = move_player(position, "down", 5)

    # The entire player should stay inside the window.
    assert result == {"x": 100, "y": WINDOW_HEIGHT - PLAYER_SIZE}

def test_player_cannot_overshoot_hud_boundary():
    # Start slightly below the HUD on a road.
    position = {"x": 375, "y": HUD_HEIGHT + 2}

    result = move_player(position, "up", 5)

    assert result == {"x": 375, "y": HUD_HEIGHT}


def test_player_can_move_away_from_hud_boundary():
    # Start directly below the HUD.
    position = {"x": 375, "y": HUD_HEIGHT}

    result = move_player(position, "down", 5)

    assert result == {"x": 375, "y": HUD_HEIGHT + 5}


def test_move_player_does_not_modify_original_position():
    # Store the original player position.
    position = {"x": 375, "y": 200}

    result = move_player(position, "right", 5)

    assert position == {"x": 375, "y": 200}
    assert result == {"x": 380, "y": 200}

##------ Building collision tests ------##

def test_player_collides_inside_building():
    # Place the player inside the Cafe.
    position = {"x": 100, "y": 200}

    assert collides_with_building(position) is True

def test_player_does_not_collide_on_road():
    # Place the player on a vertical road.
    position = {"x": 375, "y": 200}

    assert collides_with_building(position) is False

def test_player_partially_overlaps_building():
    # Place the player one pixel inside the Cafe's right edge.
    position = {"x": 299, "y": 200}

    assert collides_with_building(position) is True

def test_player_touches_building_edge():
    # Place the player directly beside the Cafe.
    position = {"x": 300, "y": 200}

    assert collides_with_building(position) is False


def test_player_collides_with_last_building():
    # Place the player inside the Apartments.
    position = {"x": 950, "y": 680}

    assert collides_with_building(position) is True

# Building collision movement tests.

def test_player_cannot_move_left_into_building():
    # Start directly beside the Cafe.
    position = {"x": 300, "y": 200}

    result = move_player(position, "left", 5)

    assert result == position


def test_player_cannot_move_up_into_building():
    # Start directly below the Cafe.
    position = {"x": 150, "y": 275}

    result = move_player(position, "up", 5)

    assert result == position


def test_player_can_move_away_from_building():
    # Start directly beside the Cafe.
    position = {"x": 300, "y": 200}

    result = move_player(position, "right", 5)

    assert result == {"x": 305, "y": 200}


def test_player_can_move_along_building_edge():
    # Start directly beside the Cafe.
    position = {"x": 300, "y": 200}

    result = move_player(position, "down", 5)

    assert result == {"x": 300, "y": 205}


def test_player_can_move_toward_building_without_collision():
    # Start ten pixels away from the Cafe.
    position = {"x": 310, "y": 200}

    result = move_player(position, "left", 5)

    assert result == {"x": 305, "y": 200}

##------ Package pickup logic ------##

def test_can_pick_up_package_when_player_is_on_package():
    # Player and package are at the same position.
    player = {"x": 100, "y": 100}
    package = {"x": 100, "y": 100}

    # The player is not already carrying a package.
    result = can_pick_up_package(player, package, False)

    # The pickup should be allowed.
    assert result is True


def test_cannot_pick_up_package_when_player_is_not_on_package():
    # Player and package are in different positions.
    player = {"x": 100, "y": 100}
    package = {"x": 200, "y": 200}

    # The pickup should not be allowed.
    result = can_pick_up_package(player, package, False)

    assert result is False


def test_cannot_pick_up_package_when_already_carrying():
    # Player is standing on the package.
    player = {"x": 100, "y": 100}
    package = {"x": 100, "y": 100}

    # The player is already carrying another package.
    result = can_pick_up_package(player, package, True)

    assert result is False

##------ Delivery Logic ------##
def test_can_deliver_package_at_correct_destination():
    # Player is at the correct delivery location.
    player = {"x": 300, "y": 200}
    destination = {"x": 300, "y": 200}

    # The player is carrying a package.
    result = can_deliver_package(player, destination, True)

    # The delivery should be allowed.
    assert result is True


def test_cannot_deliver_without_package():
    # Player is at the correct delivery location.
    player = {"x": 300, "y": 200}
    destination = {"x": 300, "y": 200}

    # The player is not carrying a package.
    result = can_deliver_package(player, destination, False)

    # The delivery should not be allowed.
    assert result is False


def test_cannot_deliver_at_wrong_destination():
    # Player is not at the delivery location.
    player = {"x": 100, "y": 100}
    destination = {"x": 300, "y": 200}

    # The player is carrying a package.
    result = can_deliver_package(player, destination, True)

    # The delivery should not be allowed.
    assert result is False

def test_can_deliver_when_player_overlaps_destination():
    # The player overlaps part of the delivery destination.
    player = {"x": 580, "y": 400}
    destination = {"x": 600, "y": 400}

    # The player is carrying a package.
    result = can_deliver_package(player, destination, True)

    # Overlapping the destination should allow delivery.
    assert result is True

##------ Scoring System ------##
def test_score_with_zero_deliveries():
    # No completed deliveries should give zero points.
    result = calculate_score(0)

    assert result == 0


def test_score_with_one_delivery():
    # One completed delivery should give 100 points.
    result = calculate_score(1)

    assert result == 100


def test_score_with_five_deliveries():
    # Five completed deliveries should give 500 points.
    result = calculate_score(5)

    assert result == 500

##------ Delivery Star Rating System ------##
def test_five_star_delivery_rating():
    # A very fast delivery should earn 5 stars.
    result = calculate_delivery_rating(24, 30)

    assert result == 5


def test_four_star_delivery_rating():
    # A good delivery should earn 4 stars.
    result = calculate_delivery_rating(18, 30)

    assert result == 4


def test_three_star_delivery_rating():
    # An average delivery should earn 3 stars.
    result = calculate_delivery_rating(12, 30)

    assert result == 3


def test_two_star_delivery_rating():
    # A slower delivery should earn 2 stars.
    result = calculate_delivery_rating(6, 30)

    assert result == 2


def test_one_star_delivery_rating():
    # A very slow delivery should earn 1 star.
    result = calculate_delivery_rating(5, 30)

    assert result == 1

##------ Overall Driver Rating ------##
def test_average_rating_multiple_deliveries():
    # Calculate the average of several delivery ratings.
    ratings = [5, 4, 5]

    result = calculate_average_rating(ratings)

    # The average should be rounded to two decimal places.
    assert result == 4.67


def test_average_rating_one_delivery():
    # A single rating should return that same rating.
    ratings = [5]

    result = calculate_average_rating(ratings)

    assert result == 5.0


def test_average_rating_no_deliveries():
    # No completed deliveries should give a rating of 0.
    ratings = []

    result = calculate_average_rating(ratings)

    assert result == 0.0

##------ Countdown Timer Logic ------##
def test_update_time_decreases_timer():
    # Start with 30 seconds and subtract 5 seconds.
    result = update_time(30, 5)

    assert result == 25


def test_update_time_reaches_zero():
    # Subtracting the exact remaining time should return zero.
    result = update_time(5, 5)

    assert result == 0


def test_update_time_does_not_go_below_zero():
    # The timer should never become negative.
    result = update_time(3, 5)

    assert result == 0

##------ Win and Loss Condition Logic ------##

def test_has_not_won_before_required_deliveries():
    # The player has not completed enough deliveries yet.
    result = has_won(4, 5)

    assert result is False


def test_has_won_at_required_deliveries():
    # Completing the required number of deliveries should win the game.
    result = has_won(5, 5)

    assert result is True


def test_has_won_above_required_deliveries():
    # Going above the required amount should still count as a win.
    result = has_won(6, 5)

    assert result is True


def test_has_not_lost_with_time_remaining():
    # The player should not lose while time is still left.
    result = has_lost(10)

    assert result is False


def test_has_lost_when_time_reaches_zero():
    # The game should be lost when no time remains.
    result = has_lost(0)

    assert result is True


def test_has_lost_if_time_is_negative():
    # Negative time should also count as a loss.
    result = has_lost(-1)

    assert result is True
