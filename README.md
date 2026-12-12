# Asteroids

A version of the classic arcade game Asteroids, written in Python with [pygame](https://www.pygame.org/). Built as a guided project from [boot.dev](https://www.boot.dev/).

## Requirements

- Python 3.13+
- pygame 2.6.1
- [uv](https://docs.astral.sh/uv/) (recommended)

## Getting started

```bash
git clone https://github.com/rai1msn/Asteroids-python.git
cd Asteroids-python
uv run main.py
```

uv installs the dependencies on the first run.

Without uv, use Python 3.13 or newer:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pygame==2.6.1
python main.py
```

## Controls

| Action | Keys |
| --- | --- |
| Move forward / backward | `W` / `S` or `↑` / `↓` |
| Rotate left / right | `A` / `D` or `←` / `→` |
| Shoot | `Space` |

Close the window to quit.

## Gameplay

Shoot asteroids and avoid crashing into them. A single hit ends the game, and your final score is printed in the terminal.

Asteroids come in five sizes. Smaller ones are worth more points, and larger ones break into more pieces:

| Size | Points | Splits into |
| --- | --- | --- |
| 5 (largest) | 1 | 4 × size 4 |
| 4 | 2 | 3 × size 3 |
| 3 | 3 | 2 × size 2 |
| 2 | 4 | 2 × size 1 |
| 1 (smallest) | 5 | Destroyed |

## Difficulty (experimental)

Two values in `constants/game_config.py` control difficulty. Both default to `1`.

- `PLAYER_DIFFICULTY`: higher values make the ship and shots slower and increase the delay between shots.
- `ASTEROIDS_DIFFICULTY`: higher values increase the number of asteroid sizes, their maximum size and their speed.

The size and points table above applies to the default settings.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Game loop, scoring and collision handling |
| `player.py` | Ship movement and shooting |
| `asteroids.py` | Asteroid drawing, movement and splitting |
| `asteroidfield.py` | Spawns asteroids from the screen edges |
| `shot.py` | Projectiles |
| `circleshape.py` | Base class for game objects, including collision detection |
| `constants/` | Screen, player and asteroid settings |
| `logger.py` | Logs game state and events |

## Logs

Each run overwrites these files as new entries are logged:

- `game_state.jsonl`: a snapshot about once per second during the first 16 seconds
- `game_events.jsonl`: asteroid hits, splits and player collisions
