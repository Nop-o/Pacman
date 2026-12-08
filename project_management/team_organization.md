# 01 - Team organization

## Members

| Member | Main focus |
|---|---|
| nmontard | Level screen (visuals, animation, turn logic, HUD, cheats), maze structure and utils, maze packaging, leaderboard import/export, user input on end screens |
| adamez-f | Entities, launching screen, menus / pause / instructions, parsing (config, clamping), main (logic, error handling) |

Shared work (done together): ghost algorithm, simulation manager, entity
optimization, leaderboard and end-screen visuals, error handling in the leaderboard.

## Working method

1. **Initial planning phase**: project structure and architecture designed
   together (see [02-project-analysis.md](02-project-analysis.md)).
2. **Task split** by functional area, each area having a clear owner
   (see table below).
3. **Decisions**: every addition or change is discussed between both members
   before being implemented.
4. **Cross-review**: each member reviews the other's code before it is merged.

## Task split

R = does the work

| Area | Task | nmontard | adamez-f |
|---|---|:-:|:-:|
| Entities | creation | | R |
| | optimization | R | R |
| | sprite retrieving | | R |
| Level screen | visuals | R | |
| | animation | R | |
| | ghost algorithm | R | R |
| | turn logic | R | |
| | HUD | R | |
| | cheats | R | |
| Launching screen | visuals | | R |
| | animation | | R |
| | ghost / Pac-Man algorithm | | R |
| Main menu / Pause / Instructions | visuals | | R |
| | animation (instructions) | | R |
| Leaderboard | visuals | R | R |
| | import / export | R | |
| | error handling | R | R |
| Game over / Victory | visuals | R | R |
| | user input | R | |
| Maze packaging | | R | |
| Simulation manager | turn logic | R | R |
| | utility functions | R | R |
| Parsing | config / data retrieving | | R |
| | clamping | | R |
| Maze | maze structure | R | |
| | maze utils | R | |
| Main | logic | | R |
| | error handling | | R |

## Decision-making

- Small decisions (naming, local implementation): decided by the owner, checked
  during code review.
- Architecture or cross-cutting decisions: discussed together, then recorded in
  [02-project-analysis.md](02-project-analysis.md).