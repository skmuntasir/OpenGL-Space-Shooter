# Architecture Notes

`src/shooter.py` is a single-module game built around one global `GameState`
object and a set of GLUT callbacks.

## Core pieces

- **`GameState`** — holds all mutable game data: player position/rotation,
  camera position, active bullets, active enemies, score, lives, and cheat
  mode flags.
- **Drawing functions** (`draw_players`, `draw_enemies`, `draw_bullets`,
  `draw_grid`, `draw_borders`, `draw_text`) — each renders one category of
  object for the current frame based on the current `GameState`.
- **Input callbacks** (`keyboard_listener`, `special_key_listener`,
  `mouse_listener`) — registered with GLUT, they mutate `GameState` in
  response to player input.
- **`idle()`** — the per-frame update loop. Advances bullets, checks
  collisions, moves enemies toward the player, and drives cheat-mode
  auto-aim/auto-fire via `update_cheat_mode()`.
- **`show_screen()`** — the GLUT display callback; clears the frame, sets up
  the camera, and calls the draw functions in order.
- **`main()`** — GLUT/window bootstrap; registers all callbacks and starts
  `glutMainLoop()`.

## Why there's no asset pipeline

Every visible object (player, enemies, bullets, arena) is built from GLUT
primitive solids (`glutSolidCube`, `gluSphere`, `gluCylinder`) combined with
matrix transforms — there are no textures, models, or audio files to manage.
