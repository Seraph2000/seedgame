# Seed Game

A Python coding gym disguised as a text adventure. It teaches algorithms and computer science by having you build things the game needs, from a blank file.

There is no framework and no AI in the game. Answers will be checked by ordinary code: test cases, random inputs, step counts and time limits.

## Who it's for

- Beginners who want computer science foundations, not only syntax
- Developers preparing for timed technical interviews, or shaking off interview rust

## Status

Early days. Right now you can walk between two rooms. The answer checker and the challenges are planned: see the milestones in `ROADMAP.md`.

## Run it

You need Python 3. Nothing else to install.

```
python main.py
```

Type `help` in the game to see the commands.

Run the tests with `python -m unittest`.

## Tech spec

**Stack:** Python 3, standard library only. Runs in a terminal, on your own machine.

**Built so far**

| File | Job |
|------|-----|
| `main.py` | Game loop: reads a command, updates the game, prints the result |
| `player.py` | `Player`: name, current room, movement |
| `world.py` | `Room` and `build_world()`: rooms are linked through an `exits` dictionary, forming a graph |
| `parser.py` | `parse()`: turns `"go north"` into `("go", "north")`. |

**Planned**

| Part | Job | How |
|------|-----|-----|
| `checker.py` | Runs a player's answer and reports pass, fail, crash or timeout | `subprocess` with a time limit |
| `challenges/` | One module per challenge: prompt, test cases, slow-but-correct solution, step limit | Plain Python modules in a registry |
| `mentor.py` | Scripted character who sets challenges | Text and rules, no AI |
| Timer and progress | Personal bests, belts, review dates | `time.perf_counter`, saved as JSON |

**Design rules**

- Checks are repeatable: random test inputs use a fixed seed.
- Efficiency is judged by counting steps, not seconds, so a slow computer isn't penalised.
- Answers run in a separate process, which guards against crashes and infinite loops. It is not a security sandbox, so only run code you trust.

## Roadmap

Milestones, lessons and drills are in [`ROADMAP.md`](ROADMAP.md).

## Licence

Apache 2.0. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
