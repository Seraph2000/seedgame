# Seed Game

A Python coding gym disguised as a text adventure. It teaches algorithms and computer science by having you build things the game needs, from a blank file.

There is no framework and no AI in the game. Answers will be checked by ordinary code: test cases, random inputs, step counts and time limits.

## Who it's for

- Beginners who want computer science foundations, not only syntax
- Developers preparing for timed technical interviews, or shaking off interview rust

## Status

Early days. You can walk between two rooms, and check answers to the first challenges with `python checker.py halvings my_answer.py`. What's next is in `ROADMAP.md`.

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

| `checker.py` | Runs a player's answer in its own process, with a time limit |
| `runner.py` | The code inside that process: loads the answer, tries fixed and random cases, counts steps, reports back through a file |
| `challenges/` | One module per stage, collected in a registry: each challenge has a story, test cases, a slow but correct solution to compare with, and a step limit |

**Planned**

| Part | Job | How |
|------|-----|-----|
| `mentor.py` | Scripted character who sets challenges | Text and rules, no AI |
| Timer and progress | Personal bests, belts, review dates | `time.perf_counter`, saved as JSON |

**Design rules**

- Checks are repeatable: random test inputs use a fixed seed.
- Efficiency is judged by counting steps, not seconds, so a slow computer isn't penalised. A step is one line of the player's code; work hidden inside a built-in like `sum()` isn't counted.
- Answers run in a separate process, which guards against crashes and infinite loops. It is not a security sandbox, so only run code you trust.

## Roadmap

Milestones, lessons and drills are in [`ROADMAP.md`](ROADMAP.md).

## Licence

Apache 2.0. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
