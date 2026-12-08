# 02 - Project analysis and choices

## Requirements breakdown

Derived from the subject and grouped into modules:

| Module | Responsibility |
|---|---|
| Parsing | Read and validate the configuration / data, clamp out-of-range values |
| Maze | Maze structure and helper functions |
| Entities | Pac-Man, ghosts, other game objects, sprites |
| Simulation manager | Turn logic and shared utilities |
| Screens | Launching, main menu, pause, instructions, level, game over, victory |
| Leaderboard | Persistence (import / export), display, error handling |
| Main | Entry point, global logic and error handling |

## Key choices and justifications

| # | Decision | Alternatives considered | Why this choice |
|---|---|---|---|
| 1 | Task split by functional area with one owner each | Split by layer (logic / UI) | Limits merge conflicts, clear responsibility |
| 2 | Mutual code review before merge | Merge without review | Quality, shared knowledge of the whole code base |
| 3 | Ghost algorithm designed by one person alone, completed by the second | One person alone | Most complex part, benefits from two viewpoints |


## Constraints

- Deadline: 3 weeks
- Team size: 2
- Technical constraints from the subject: use a graphics library similar to MiniLibX (mlx)