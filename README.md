# Traffic Dodging Game

A small traffic-dodging game made entirely with Python 3 and Pygame. Move the car around the window to avoid the traffic obstacle and the screen edges. Hitting an obstacle or leaving the play area displays the crash message.

## Requirements

- Python 3.13 or newer
- Pygame 2.6.1 or newer

## Run the game

From the project root, install Pygame and start the game:

```bash
python -m pip install "pygame>=2.6.1"
python src/my_game/game.py
```

The car image is included at `src/my_game/racecar.png` and is loaded relative to the game file.

## Controls

Use the arrow keys to move the car:

| Key | Action |
| --- | --- |
| ← | Move left |
| → | Move right |
| ↑ | Move up |
| ↓ | Move down |

Close the game window to quit.
