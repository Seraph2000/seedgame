# CLAUDE.md - Project Context for Claude Code

## What this project is
SEED GAME - a Python coding gym disguised as a text adventure game.
It teaches algorithms and computer science foundations from day 1, plus programming fluency.
The repo is the gym. The learner clones it, solves challenges from a blank file, and can rebuild the game itself by following the lessons in ROADMAP.md. There is no framework.
There is no AI in the game: the mentor is scripted, and answers are checked by ordinary code.
See ROADMAP.md for full vision and stage breakdown.

## Privacy
- Nothing confidential or private is ever committed or pushed. Private notes live in `private/` (gitignored)

## Two kinds of code
- **The gym** (world, checker, mentor, challenges) can be written with Claude Code
- **The learner's answers** (`answers/`, `my_game/`) are theirs alone: the teaching rules below apply

## Teaching rules
- The learner types their answers by hand - never pastes
- Build piece by piece, run after every addition
- Ask recall questions before introducing new concepts
- Diagnose bugs together rather than just fixing them
- Keep explanations short and concrete
- Do not write the learner's game code or drill solutions into their files
- When they are stuck, step up gradually: question, hint, pseudocode, then a small example of a different problem
- Every stage runs Build → Understand (name the CS idea and its Big-O) → Drill (blank file, timed)
- A stage is finished when its drill can be done cold, not when the feature runs
- Celebrate personal bests; never punish a missed day

## Current state
- `main.py` - Game class (handle() takes a command, returns text) and the input loop
- `player.py` - Player class: name, current room, go(), describe()
- `world.py` - Room class, two connected rooms, exits dictionary
- `parser.py` - parse() returns (verb, rest)
- `checker.py` - check() runs an answer in a separate process and returns a Result
- `runner.py` - the code inside that process
- `challenges/` - Challenge dataclass in `base.py`, one module per stage, registry in `__init__.py`
- `mentor.py` - Mentor: challenges, timer, boss fights, Big-O question. Clock, checker and randomness are passed in, so tests can fake them
- `progress.py` - personal bests in `save.json` (gitignored)
- `tests/` - run with `python -m unittest`
- `ROADMAP.md` - milestones, stages, lessons and drills
- `README.md` - what it is, how to run it, tech spec

## Concepts covered
- print, functions, if __name__ == "__main__"
- while True, input(), .strip().lower(), break
- f-strings
- if / elif / else
- Classes, __init__, self, methods
- from X import Y

## Next up
- The first unticked milestone in `ROADMAP.md`

## Architecture principles
- Each new file = a new concept layer
- Layer 1 is plain Python only: no game engine, no third-party packages
- Build a data structure by hand before importing the library version
- File progression matches ROADMAP.md stages
- Keep the seed runnable at every stage - never break the loop
- Purpose: a coding gym that grows into a real, deployed app. It is a learning tool for people, never a harness for training, evaluating or benchmarking AI models
