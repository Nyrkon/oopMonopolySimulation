# Monopoly Simulation

This repository contains an object-oriented simulation of the board game Monopoly. Several computer-controlled players play against each other on the standard 40-tile board, and the game is visualized live using Matplotlib.

## Current Features

- Standard 40-tile Monopoly board with properties, railroads, utilities, action tiles, Chance and Community Chest
- Configurable number of players, starting money, and round limit
- Players with individual risk settings (`tradeCushion`, `buyHouseCushion`) that influence their strategy
- Dice rolling, movement around the board, and collecting money for passing GO
- Rolling doubles (extra turn, jail after repeated doubles)
- Jail mechanics (Go to Jail tile, jail-free cards, paying a fine, rolling doubles to leave)
- Buying unowned properties
- Rent calculation for streets (by number of houses and monopoly), railroads (by number of owned railroads), and utilities (by dice roll)
- Detection of monopolies (full colour group owned by one player)
- Building houses and hotels on monopolies
- Trading: a player who lacks only one property of a colour group tries to buy it from its owner at a premium
- Chance and Community Chest cards (money, going to jail, moving to a tile, jail-free card)
- Taxes
- Bankruptcy handling: the player sells houses and properties to cover debt, and is eliminated when this is not enough
- The game ends when the round limit is reached or only one player remains
- Live visualization using Matplotlib: board, tile owners, building levels, player positions, and a chart of players' money
- Final results with the winner and the ownership of all properties

## Project Structure

```text
├── src/
│   ├── main.py      # Main program, game setup, and main game loop
│   ├── models.py    # Classes Agent (player), Tile, Building, and ActionTile
│   ├── map.py       # Data about the board: tile names, properties (prices, rents, groups), and action tiles
│   ├── cards.py     # Chance and Community Chest cards
│   ├── gui.py       # Visualization of the board and the chart of money (class MonopolyGUI)
│   └── tests.py     # Basic tests of important methods
└── README.md
```

## Technologies

- Python 3
- Matplotlib
- NumPy

## Installation

Install the required libraries using the following command in the terminal:

```bash
python -m pip install matplotlib numpy
```

## Running the Simulation

1. Navigate to the `src` directory in the terminal and run the simulation:

```bash
cd src
python main.py
```

The game parameters (number of players, starting money, round limit, risk settings) can be adjusted at the top of `main.py`.

2. To run the basic tests (from the `src` directory):

```bash
python tests.py
```

## Project Status

The project implements a functional simulation of Monopoly with multiple players, property trading, building, cards, bankruptcy handling, and a live visualization using Matplotlib. Some rules are simplified (for example, houses are not built evenly across a colour group, and there is no mortgage logic in the game loop).

## AI Usage

In accordance with course guidelines, AI tools were used selectively during development:

- **Core simulation logic (`main.py`, `models.py`, `tests.py`):** ~95% written manually.
- **Visualization and game data (`gui.py`, `map.py`, `cards.py`):** 99% AI-generated.