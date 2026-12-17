import pytest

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
from logic import calculate_player_speed, move_vehicle, collides_with_vehicle, calculate_traffic_speed
from logic import get_level_settings, is_level_complete, is_final_level
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, PLAYER_SIZE, HUD_HEIGHT, VEHICLE_WIDTH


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

def test_can_pick_up_package_when_carrying_one():
    # The player still has two available inventory spaces.
    player = {"x": 300, "y": 320}
    package = {"x": 300, "y": 320}
    carried_packages = [{"id": 1}]

    assert can_pick_up_package(player, package, carried_packages) is True


def test_can_pick_up_package_when_one_space_remains():
    # The player has exactly one inventory space remaining.
    player = {"x": 300, "y": 320}
    package = {"x": 300, "y": 320}
    carried_packages = [{"id": 1}, {"id": 2}]

    assert can_pick_up_package(player, package, carried_packages) is True


def test_cannot_pick_up_package_with_zero_capacity():
    # The player has no available carrying capacity.
    player = {"x": 300, "y": 320}
    package = {"x": 300, "y": 320}
    carried_packages = []

    assert can_pick_up_package(player, package, carried_packages, 0) is False

def test_can_deliver_while_carrying_multiple_packages():
    # Carry two packages with different destinations.
    player = {"x": 600, "y": 320}
    package1 = {"id": 1, "destination": {"x": 600, "y": 320}}
    package2 = {"id": 2, "destination": {"x": 900, "y": 320}}
    carried_packages = [package1, package2]

    assert can_deliver_package(player, package1, carried_packages) is True

def test_cannot_deliver_package_not_in_inventory():
    # Carry package 2 but attempt to deliver package 1.
    player = {"x": 600, "y": 320}
    package1 = {"id": 1, "destination": {"x": 600, "y": 320}}
    package2 = {"id": 2, "destination": {"x": 900, "y": 320}}
    carried_packages = [package2]

    assert can_deliver_package(player, package1, carried_packages) is False

def test_can_deliver_second_package_first():
    # Arrive at the second package's destination first.
    player = {"x": 900, "y": 320}
    package1 = {"id": 1, "destination": {"x": 600, "y": 320}}
    package2 = {"id": 2, "destination": {"x": 900, "y": 320}}
    carried_packages = [package1, package2]

    assert can_deliver_package(player, package2, carried_packages) is True
    assert can_deliver_package(player, package1, carried_packages) is False

def test_timer_multiple_seconds_elapsed():
    assert update_time(90, 5) == 85


def test_timer_no_elapsed_time():
    assert update_time(90, 0) == 90


def test_timer_exactly_zero():
    assert update_time(5, 5) == 0


def test_timer_extreme_elapsed_time():
    assert update_time(90, 10000) == 0


def test_timer_already_expired():
    assert update_time(0, 5) == 0

def test_rating_zero_time_limit():
    with pytest.raises(ValueError):
        calculate_delivery_rating(10, 0)


def test_rating_negative_time_limit():
    with pytest.raises(ValueError):
        calculate_delivery_rating(10, -30)


def test_rating_exact_five_star_boundary():
    assert calculate_delivery_rating(80, 100) == 5


def test_rating_below_five_star_boundary():
    assert calculate_delivery_rating(79, 100) == 4


def test_rating_exact_four_star_boundary():
    assert calculate_delivery_rating(60, 100) == 4


def test_rating_below_four_star_boundary():
    assert calculate_delivery_rating(59, 100) == 3


def test_rating_exact_three_star_boundary():
    assert calculate_delivery_rating(40, 100) == 3


def test_rating_below_three_star_boundary():
    assert calculate_delivery_rating(39, 100) == 2


def test_rating_exact_two_star_boundary():
    assert calculate_delivery_rating(20, 100) == 2


def test_rating_below_two_star_boundary():
    assert calculate_delivery_rating(19, 100) == 1


def test_rating_no_time_remaining():
    assert calculate_delivery_rating(0, 100) == 1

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
    # Place the player directly on the package.
    player = {"x": 300, "y": 320}
    package = {"x": 300, "y": 320}
    carried_packages = []

    assert can_pick_up_package(player, package, carried_packages) is True


def test_cannot_pick_up_package_when_player_is_not_on_package():
    # Place the player far away from the package.
    player = {"x": 300, "y": 320}
    package = {"x": 600, "y": 320}
    carried_packages = []

    assert can_pick_up_package(player, package, carried_packages) is False


def test_cannot_pick_up_package_when_inventory_is_full():
    # Fill the player's inventory.
    player = {"x": 300, "y": 320}
    package = {"x": 300, "y": 320}
    carried_packages = [{"id": 1}, {"id": 2}, {"id": 3}]

    assert can_pick_up_package(player, package, carried_packages) is False

##------ Delivery Logic ------##

def test_can_deliver_package_at_correct_destination():
    # Place the player at the correct destination.
    player = {"x": 600, "y": 320}
    package = {"id": 1, "destination": {"x": 600, "y": 320}}
    carried_packages = [package]

    assert can_deliver_package(player, package, carried_packages) is True


def test_cannot_deliver_without_package():
    # Place the player at the destination with an empty inventory.
    player = {"x": 600, "y": 320}
    package = {"id": 1, "destination": {"x": 600, "y": 320}}
    carried_packages = []

    assert can_deliver_package(player, package, carried_packages) is False


def test_cannot_deliver_at_wrong_destination():
    # Place the player away from the package's destination.
    player = {"x": 300, "y": 320}
    package = {"id": 1, "destination": {"x": 600, "y": 320}}
    carried_packages = [package]

    assert can_deliver_package(player, package, carried_packages) is False


def test_can_deliver_when_player_overlaps_destination():
    # Place the player partially over the destination.
    player = {"x": 580, "y": 320}
    package = {"id": 1, "destination": {"x": 600, "y": 320}}
    carried_packages = [package]

    assert can_deliver_package(player, package, carried_packages) is True


##------ Weight-based movement speed tests ------##

def test_player_speed_without_packages():
    # The player should move at full speed.
    carried_packages = []

    assert calculate_player_speed(carried_packages) == 5


def test_player_speed_with_one_package():
    # One package should reduce speed by one.
    carried_packages = [{"id": 1}]

    assert calculate_player_speed(carried_packages) == 4


def test_player_speed_with_two_packages():
    # Two packages should reduce speed by two.
    carried_packages = [{"id": 1}, {"id": 2}]

    assert calculate_player_speed(carried_packages) == 3


def test_player_speed_with_full_inventory():
    # A full inventory should reduce speed to the minimum.
    carried_packages = [{"id": 1}, {"id": 2}, {"id": 3}]

    assert calculate_player_speed(carried_packages) == 2


def test_player_speed_cannot_go_below_minimum():
    # Simulate an inventory exceeding the maximum capacity.
    carried_packages = [{"id": 1}, {"id": 2}, {"id": 3}, {"id": 4}, {"id": 5}]

    assert calculate_player_speed(carried_packages) == 2


def test_player_speed_increases_after_delivery():
    # Start with two packages.
    carried_packages = [{"id": 1}, {"id": 2}]

    assert calculate_player_speed(carried_packages) == 3

    # Simulate delivering one package.
    carried_packages.pop()

    assert calculate_player_speed(carried_packages) == 4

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

##------ Traffic movement tests ------##

def test_vehicle_moves_right():
    vehicle = {"x": 100, "y": 310, "speed": 3}
    assert move_vehicle(vehicle)["x"] == 103


def test_vehicle_moves_left():
    vehicle = {"x": 100, "y": 310, "speed": -3}
    assert move_vehicle(vehicle)["x"] == 97


def test_vehicle_wraps_right_boundary():
    vehicle = {"x": WINDOW_WIDTH - 1, "y": 310, "speed": 3}
    assert move_vehicle(vehicle)["x"] == -VEHICLE_WIDTH


def test_vehicle_wraps_left_boundary():
    vehicle = {"x": -VEHICLE_WIDTH + 1, "y": 310, "speed": -3}
    assert move_vehicle(vehicle)["x"] == WINDOW_WIDTH


def test_vehicle_original_position_unchanged():
    vehicle = {"x": 100, "y": 310, "speed": 3}
    move_vehicle(vehicle)
    assert vehicle["x"] == 100


##------ Vehicle collision tests ------##

def test_player_collides_with_vehicle():
    player = {"x": 100, "y": 310}
    vehicle = {"x": 100, "y": 310}
    assert collides_with_vehicle(player, vehicle) is True


def test_player_does_not_collide_with_vehicle():
    player = {"x": 100, "y": 310}
    vehicle = {"x": 500, "y": 310}
    assert collides_with_vehicle(player, vehicle) is False


def test_player_touches_vehicle_edge():
    player = {"x": 100, "y": 310}
    vehicle = {"x": 100 + PLAYER_SIZE, "y": 310}
    assert collides_with_vehicle(player, vehicle) is False


def test_player_partially_overlaps_vehicle():
    player = {"x": 100, "y": 310}
    vehicle = {"x": 100 + PLAYER_SIZE - 1, "y": 310}
    assert collides_with_vehicle(player, vehicle) is True


##------ Traffic slowdown tests ------##

def test_normal_speed_without_collision():
    assert calculate_traffic_speed([], False) == 5


def test_speed_after_traffic_collision():
    assert calculate_traffic_speed([], True) == 3


def test_speed_with_package_and_collision():
    assert calculate_traffic_speed([{"id": 1}], True) == 2


def test_traffic_speed_never_reaches_zero():
    packages = [{"id": 1}, {"id": 2}, {"id": 3}]
    assert calculate_traffic_speed(packages, True) == 1


##------ Police penalty tests ------##

def test_police_collision_time_penalty():
    assert update_time(30, 5) == 25


def test_police_penalty_cannot_make_time_negative():
    assert update_time(3, 5) == 0


##------ Level settings tests ------##

def test_level_one_settings():
    settings = get_level_settings(1)
    assert settings["time_limit"] == 90
    assert settings["capacity"] == 2
    assert settings["vehicle_count"] == 1


def test_level_two_settings():
    settings = get_level_settings(2)
    assert settings["time_limit"] == 80
    assert settings["capacity"] == 3
    assert settings["vehicle_count"] == 3


def test_level_three_settings():
    settings = get_level_settings(3)
    assert settings["time_limit"] == 70
    assert settings["capacity"] == 3
    assert settings["vehicle_count"] == 4


def test_invalid_level_zero():
    with pytest.raises(ValueError):
        get_level_settings(0)


def test_invalid_level_above_maximum():
    with pytest.raises(ValueError):
        get_level_settings(4)


def test_level_settings_defensive_copy():
    settings = get_level_settings(1)
    settings["time_limit"] = 0

    assert get_level_settings(1)["time_limit"] == 90


##------ Level completion tests ------##

def test_level_not_complete():
    assert is_level_complete(4, 5) is False


def test_level_complete():
    assert is_level_complete(5, 5) is True


def test_level_complete_above_required():
    assert is_level_complete(6, 5) is True


def test_level_complete_zero_deliveries():
    assert is_level_complete(0, 5) is False


##------ Final level tests ------##

def test_first_level_is_not_final():
    assert is_final_level(1) is False


def test_second_level_is_not_final():
    assert is_final_level(2) is False


def test_third_level_is_final():
    assert is_final_level(3) is True