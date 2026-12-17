
# Delivery Dash

# Author: Damaris Lubin 

## Game Overview

Delivery Dash is a top-down delivery simulation game developed using Python and Pygame-CE. The player navigates a city, collects packages, and delivers them to their corresponding destinations before time runs out.

The game features three progressively challenging levels, moving traffic, police vehicles, building obstacles, multiple-package inventory, weight-based movement, and a driver rating system.

## Game Objective

Complete five deliveries per level across three levels, for a total of 15 successful deliveries.

Each successful delivery earns 100 points. The maximum possible score is 1,500 points.

The player wins by completing all three levels and loses if a level's timer expires.


## Game Screenshots

### Start Screen

![Start Screen](assets/NewHomescreen.png)

### Gameplay

![Gameplay](assets/NewGameplay.png)


## Gameplay Features

- Three levels with increasing difficulty.
- Expanded city map with roads, intersections, and buildings.
- Building collision detection.
- Multiple-package inventory system.
- Numbered packages and corresponding delivery destinations.
- Weight-based movement speed.
- Moving traffic vehicles.
- Temporary movement penalties from traffic collisions.
- Five-second time penalties from police collisions.
- Driver rating based on delivery efficiency.
- Cumulative scoring and average driver rating.
- Start, victory, and game-over screens.
- Restart functionality.


## Level Progression

| Feature | Level 1 | Level 2 | Level 3 |
|---|---|---|---|
| Required Deliveries | 5 | 5 | 5 |
| Time Limit | 90 seconds | 80 seconds | 70 seconds |
| Carrying Capacity | 2 | 3 | 3 |
| Traffic Vehicles | 1 | 3 | 3 |
| Police Vehicles | 0 | 0 | 1 |

The player's score and driver ratings carry over between levels. Packages, traffic positions, inventory, and the timer reset when a new level begins.

## Controls

| Key | Action |
|---|---|
| W or Up Arrow | Move Up |
| A or Left Arrow | Move Left |
| S or Down Arrow | Move Down |
| D or Right Arrow | Move Right |
| SPACE | Start Game |
| R | Restart After Winning or Losing |
| ESC | Quit From Menu or End Screen |

Packages are automatically collected when the player overlaps a pickup location and has available inventory space.

Deliveries are automatically completed when the player reaches the corresponding destination while carrying the correct package.

## Installation and Setup

### Requirements

- Python 3
- Pygame-CE
- Pytest

### Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Activate the Virtual Environment

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Game

```bash
python main.py
```

## Project Architecture

The project separates gameplay logic from graphical rendering to improve maintainability and allow independent unit testing.

| File | Responsibility |
|---|---|
| main.py | Main game loop, player input, game states, and level progression |
| constants.py | Game dimensions, building locations, level settings, and gameplay configuration |
| logic.py | Movement, collision detection, package handling, scoring, ratings, timers, and level rules |
| graphics.py | City map, player, packages, destinations, vehicles, and HUD rendering |
| screens.py | Start, game-over, and victory screens |
| test_logic.py | Pytest unit tests for core gameplay mechanics |
| requirements.txt | Project dependencies |
| assets/ | Game images and graphical assets |
| README.md | Project documentation |

Core gameplay rules are separated from Pygame rendering so they can be tested independently.

## Testing

The project uses Pytest to verify gameplay logic and edge cases.

Run the complete test suite using:

```bash
python -m pytest -v
```

The test suite covers:

- Player movement in all four directions.
- Window and HUD boundaries.
- Building collision detection.
- Movement restrictions around buildings.
- Package pickup and inventory capacity.
- Package delivery and destination matching.
- Multiple-package handling.
- Weight-based movement speed.
- Traffic movement and screen wrapping.
- Vehicle collision detection.
- Traffic slowdown calculations.
- Police time penalties.
- Score calculations.
- Driver rating calculations.
- Average rating calculations.
- Timer accuracy at the logic-function level.
- Invalid inputs and boundary conditions.
- Level settings and progression rules.
- Win and loss conditions.

## Presentation 2 Feedback and Improvements

During the prototype presentation, feedback was provided to improve the game's complexity, difficulty, and overall gameplay experience.

| Feedback | Implementation |
|---|---|
| Add obstacles | Buildings now prevent player movement through them. |
| Add traffic and vehicles | Moving vehicles travel throughout the city and temporarily slow the player after collisions. |
| Add a police system | Police vehicles appear in Level 3 and deduct five seconds after a collision. |
| Add a level system | Three levels introduce increasing difficulty, shorter timers, and additional traffic. |
| Expand the map and provide different routes | The city was expanded to include additional buildings, roads, and intersections. |
| Allow multiple packages | Players can carry multiple packages and choose their delivery order. |
| Reduce speed based on carried packages | Movement speed decreases as the number of carried packages increases. |

The police system uses collision-based time penalties rather than a full police pursuit system to keep the mechanic manageable within the project's scope.

The three levels reuse the same city layout while increasing gameplay difficulty through traffic, carrying capacity, and time restrictions.

## Previous Presentation Feedback

A driver rating system was implemented in response to earlier presentation feedback. Players receive a rating from one to five based on how efficiently they complete individual deliveries.

The overall driver rating is calculated using the average of all completed delivery ratings.

## Version Control

Git and GitHub were used throughout development to track incremental changes, gameplay improvements, bug fixes, documentation, and unit tests.

## Technologies Used

- Python
- Pygame-CE
- Pytest
- Git
- GitHub
- Visual Studio Code






obstacles - traffic, police system, vehicles

level system after a few rounds

bigger map, different routes

grab more than one package/object for delivery, slows down player depending on how many objects the player is holding




