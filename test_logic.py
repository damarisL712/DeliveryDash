from logic import move_player


def test_move_player_right():
    # Start the player at a known position.
    position = {"x": 100, "y": 100}

    # Move the player to the right by 5 pixels.
    result = move_player(position, "right", 5)

    # The x position should increase while y stays the same.
    assert result == {"x": 105, "y": 100}


def test_move_player_left():
    # Start the player at a known position.
    position = {"x": 100, "y": 100}

    # Move the player to the left by 5 pixels.
    result = move_player(position, "left", 5)

    # The x position should decrease while y stays the same.
    assert result == {"x": 95, "y": 100}


def test_move_player_up():
    # Start the player at a known position.
    position = {"x": 100, "y": 100}

    # Move the player upward by 5 pixels.
    result = move_player(position, "up", 5)

    # The y position should decrease while x stays the same.
    assert result == {"x": 100, "y": 95}


def test_move_player_down():
    # Start the player at a known position.
    position = {"x": 100, "y": 100}

    # Move the player downward by 5 pixels.
    result = move_player(position, "down", 5)

    # The y position should increase while x stays the same.
    assert result == {"x": 100, "y": 105}