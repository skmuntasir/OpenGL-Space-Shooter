# OpenGL Space Shooter

A 3D top-down shooter built from scratch in Python using raw OpenGL (PyOpenGL) and GLUT — no game engine, no external assets. Every object on screen (player, enemies, bullets, arena) is rendered with primitive OpenGL shapes and transforms.

## Description

You control a soldier standing on a bordered grid arena. Spheroid enemies continuously spawn around you and close in from all directions. Rotate to aim, fire bullets to destroy enemies before they reach you, and survive as long as possible — losing all lives or missing too many shots ends the game.

The project also includes a built-in **cheat / autopilot mode** that automatically rotates the player and fires at any enemy that comes into the forward cone, useful for demoing the game without manual input.

## Features

- Real-time 3D rendering with a custom-built humanoid player model (torso, arms, legs, head) assembled from OpenGL primitives
- Enemy spawning system that keeps up to 5 enemies alive at once, with pulsing size animation
- First-person and third-person camera modes, freely toggleable mid-game
- Manual camera controls (rotate, zoom in/out, pan) in third-person mode
- Cheat mode with auto-aim and auto-fire, plus a toggle for whether the camera follows the aim direction
- Collision detection between bullets/enemies and enemies/player
- Live on-screen HUD: score, remaining lives, missed-bullet count
- Game-over and restart flow (press `R` to reset instantly)
- Verbose console action log for every input event (useful for debugging or demoing game logic)

## Technologies Used

- **Python 3**
- **PyOpenGL** — OpenGL bindings for Python
- **GLUT** (via PyOpenGL) — windowing, input handling, and the render loop

## Project Structure

```
OpenGL-Space-Shooter/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── src/
│   └── shooter.py        # Game entry point and all game logic
├── assets/                # No external assets — all visuals are procedural OpenGL primitives
├── screenshots/           # Add gameplay screenshots here
└── docs/
    └── ARCHITECTURE.md    # Notes on code structure
```

## Installation

**Requirements**
- Python 3.8+
- A system with OpenGL/GLUT support (freeglut on Linux, bundled on Windows/macOS)

```bash
git clone https://github.com/skmuntasir/OpenGL-Space-Shooter.git
cd OpenGL-Space-Shooter
pip install -r requirements.txt
```

On Linux, you may also need the freeglut system library:

```bash
sudo apt install freeglut3-dev
```

On macOS:

```bash
brew install freeglut
```

## How to Run

```bash
python src/shooter.py
```

A window titled **"3D OpenGL Game"** will open.

## Controls

| Key / Input           | Action                                      |
| ---------------------- | -------------------------------------------- |
| `W` / `S`               | Move forward / backward                     |
| `A` / `D`               | Rotate left / right                         |
| Left Mouse Click        | Fire bullet in the direction you're facing  |
| Right Mouse Click       | Toggle first-person / third-person camera   |
| Arrow Keys              | Rotate / raise / lower the third-person camera |
| `I` / `O`               | Zoom camera in / out (third-person only)    |
| `C`                     | Toggle cheat mode (auto-aim + auto-fire)    |
| `V`                     | Toggle camera-follows-aim (cheat mode only) |
| `R`                     | Restart the game                            |

## Screenshots

_Add gameplay screenshots to the `screenshots/` folder and reference them here, e.g.:_

```markdown
![Gameplay](screenshots/gameplay.png)
```

## Future Improvements

- Textured models instead of flat-shaded primitives
- Sound effects for firing and hits
- Difficulty scaling (enemy spawn rate, speed) over time
- Persistent high-score tracking

## License

This project is licensed under the [MIT License](LICENSE).

## Author

**Sk Tasrian Muntasir**
[GitHub](https://github.com/skmuntasir) · [LinkedIn](https://linkedin.com/in/skmuntasir)
