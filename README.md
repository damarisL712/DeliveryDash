# Delivery Dash

## Author: Damaris Lubin 

## Project Overview

Delivery Dash is a top-down timed delivery game built with Python and Pygame-CE.

The player controls a delivery driver who must pick up packages and deliver them to the correct destinations before time runs out. Each completed delivery earns points and receives a star rating based on how efficiently the delivery was completed.

The goal is to complete 5 successful deliveries before the countdown reaches zero while maintaining the highest driver rating possible.

This project focuses on building a complete game from the ground up while separating game logic from rendering so that core functionality can be tested independently with Pytest.

---

## Core Gameplay

The main gameplay loop is:

1. Move around the map using WASD or the arrow keys.
2. Travel to the active package pickup location.
3. Pick up the package.
4. Travel to the correct delivery destination.
5. Complete the delivery before time runs out.
6. Earn points and receive a 1–5 star delivery rating.
7. Begin the next delivery.
8. Complete 5 deliveries to win the game.

---


## Game Screenshots

### Home Screen

![Home Screen](DeliveryDash/assets/Homescreenn.png)

### Gameplay

![Gameplay](DeliveryDash/assets/gameplay.png)

## Win and Loss Conditions

### Win Condition

Complete 5 successful deliveries before the timer reaches zero.

### Loss Condition

The timer reaches zero before the player completes all required deliveries.

---

## Scoring System

Each successful delivery earns:


100 points
```

The player's score increases after every completed delivery.

---

## Driver Rating System

Each completed delivery receives a rating from 1 to 5 stars based on delivery efficiency.

Faster deliveries earn better ratings.

Example:

```
Delivery 1: ★★★★★
Delivery 2: ★★★★☆
Delivery 3: ★★★★★

Overall Driver Rating: 4.7 / 5
```

The overall driver rating is calculated from all completed delivery ratings.

This system adds another goal beyond simply completing the deliveries: the player is encouraged to finish each route as efficiently as possible.

---

## Planned Features

### Core Features

- WASD and arrow-key movement
- Screen boundary checking
- Package pickup
- One package carried at a time
- Delivery destinations
- Countdown timer
- Score tracking
- Delivery star ratings
- Overall driver rating
- Win and loss conditions
- Start screen
- Win and game-over screens
- Pytest unit testing

### Stretch Features

- Buildings and map obstacles
- Traffic or moving hazards
- Multiple pickup and delivery locations
- Increasing difficulty
- Bonus deliveries
- Different package values
- Sound effects
- Animated player and package sprites
- High-score saving
- Improved city-style map graphics

---

## Project Architecture

```
DeliveryDash/
│
├── main.py
├── constants.py
├── logic.py
├── graphics.py
├── screens.py
├── test_logic.py
├── requirements.txt
└── README.md
```

### `main.py`

Runs the main Pygame game loop.

Responsibilities include:

- Initializing Pygame
- Processing keyboard input
- Managing the active game session
- Connecting game logic with rendering
- Updating the display each frame

---

### `constants.py`

Stores fixed game settings used throughout the project.

Examples include:

- Window width and height
- Frames per second
- Player speed
- Starting timer value
- Delivery goal
- Points per delivery
- Colors

Keeping these values in one location makes the project easier to maintain and adjust.

---

### `logic.py`

Contains the pure game logic.

This file does not handle Pygame drawing.

Planned logic includes:

- Player movement
- Boundary checking
- Package pickup
- Delivery validation
- Score calculations
- Delivery star ratings
- Average driver rating
- Timer updates
- Win conditions
- Loss conditions

Separating this logic from Pygame allows the game rules to be tested independently using Pytest.

---

### `graphics.py`

Handles all visual rendering during gameplay.

Responsibilities include drawing:

- Player
- Packages
- Delivery destinations
- Map
- Score
- Timer
- Driver rating

---

### `screens.py`

Handles screens outside the main gameplay loop.

Examples include:

- Start screen
- Instructions screen
- Win screen
- Game-over screen

---

### `test_logic.py`

Contains the Pytest test suite for the pure functions in `logic.py`.

Testing includes both normal behavior and edge cases such as:

- Movement at screen boundaries
- Attempting to pick up a package while already carrying one
- Delivering to the wrong destination
- Timer reaching exactly zero
- Rating threshold boundaries
- Empty driver-rating history
- Win and loss threshold conditions

---

## Technologies

- Python
- Pygame-CE
- Pytest
- Git
- GitHub
- Visual Studio Code

---




obstacles - traffic, police system, vehicles

level system after a few rounds

bigger map, different routes

grab more than one package/object for delivery, slows down player depending on how many objects the player is holding




