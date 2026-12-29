# SEED GAME - Roadmap

## Vision
A Python coding gym disguised as a text adventure game.
The learner codes INSIDE the game (mentor NPC challenges) AND OUTSIDE (building the game IS the curriculum).
Every new concept becomes a new feature in a world you can see change.

## Purpose
Learn to be a software engineer by doing:
1. **Algorithms and computer science** - from day 1, understood inside out because the game needs them
2. **Fluency** - manual coding muscle memory, up to timed technical screens (Toptal-style)
3. **Real-world engineering** - grow the seed into a deployed web app, learning architecture, testing and deployment along the way

Seed Game is a learning tool for people. It is not for training, evaluating or benchmarking AI models.

---

## What success looks like

The player has the working knowledge of an informal computer science degree, and can walk into a hard technical interview prepared for any standard round.

They can prove it. From a blank file, with no AI and no notes, they can:

- **Solve** two unseen medium problems in 45 minutes, and make real progress on a hard one
- **Recognise** which pattern fits an unlabelled problem, and say why
- **Explain** their thinking out loud while coding, including Big-O time and space
- **Build** core data structures from memory: linked list, hash map, heap, binary tree, graph
- **Design** a simple system and defend the trade-offs
- **Repeat it** - pass three final bosses in a row, on different days, with new problems

---

## From first principles

There is no framework. The learner clones the repo, solves challenges from a blank file, and can rebuild the game itself by following the lessons below.

- **Layer 1 uses plain Python only** - no game engine, no third-party packages
- **Build it before you import it** - write your own stack, queue and heap first, then meet `deque` and `heapq`
- **The repo gives the world, lessons and checks** - never model answers. The checker does hold slow reference solutions, so don't peek in `challenges/`
- **No AI in the game** - the mentor is scripted, and every answer is checked by ordinary code

---

## How every stage works

1. **Build** - add a feature to the game, typed by hand
2. **Understand** - name the computer science idea underneath it, and its Big-O cost
3. **Drill** - solve the same idea in a new disguise, from a blank file, against the clock

A stage is finished when the drill can be done cold, not when the feature runs.

## How answers are checked

Plain, predictable code. The same answer always gets the same result.

- **Known cases** - fixed inputs with known outputs, including edge cases (empty, one item, duplicates)
- **Random cases** - hundreds of generated inputs, compared with a slow but obviously correct solution
- **Rules** - facts that must always hold, e.g. a sorted list is in order and has the same items
- **Efficiency** - count steps as the input grows, so an O(n²) answer fails an O(n log n) challenge
- **Time limit** - each answer runs in its own process, so an infinite loop can't freeze the game

Code can't judge a spoken explanation or a system design. For those, the player sees how their own step count grew, picks the Big-O from a list, then marks themselves against a checklist.

## The hook - addictive to get good

The reward is visible skill, not points for showing up.

- **Short rounds** - 5 to 10 minutes, instant pass/fail, instant retry
- **Personal bests** - race your own previous time on every drill
- **Belts per pattern** - learned → solved cold → solved cold under time → solved in an unfamiliar disguise
- **Powers** - mastering an algorithm unlocks it in the world (master BFS, gain a compass that shows the shortest path)
- **Rust** - unpractised skills fade and come back for review (spaced repetition)
- **Mini-bosses** - a 10-minute timed fight at the end of every stage, using only what has been taught so far
- **Boss fights** - a timed, mixed set with no hint about which pattern applies
- **No punishment** - a missed day never wipes out progress

---

## Milestones to v1.0

Ten milestones, each planned at 4-6 hours (40-60 hours in total). The hours are estimates.

| # | Milestone | Done when |
|---|-----------|-----------|
| 1 ✓ | **The world works** - parser wired in, location bug fixed | You can walk around, and `who am i` names the right room |
| 2 ✓ | **The checker** - run a player's answer in its own process with a time limit | Right, wrong, crashing and never-ending answers are all reported correctly |
| 3 ✓ | **Tougher checks** - edge cases, random cases, step counting | A correct but too-slow answer fails, and says why |
| 4 ✓ | **The mentor** - scripted NPC, timer, saved personal bests, first mini-boss | You can beat the Stage 1 mini-boss and see your time next session |
| 5 | **Stacks and strings** - undo, bracket spells | Steps 6.1-6.2 are playable |
| 6 | **Search, sort, hash maps** - loot and inscriptions | Steps 6.3-6.4 are playable |
| 7 | **Mazes** - recursion, depth-first and breadth-first search | Steps 6.5-6.6 are playable, and mastering BFS unlocks the compass |
| 8 | **Locks and costly paths** - backtracking, heaps, Dijkstra | Steps 6.7-6.8 are playable |
| 9 | **Treasure and the final boss** - dynamic programming, timed mixed set | Steps 6.9-6.10 are playable |
| 10 | **Release** - belts, rust reviews, tests, docs | A new player can clone it and start without help |

After v1.0: the degree track, then the later layers below.

---

## Layer 1: The Seed (text-based core)

### Stage 1 - The loop ✓
**File:** `main.py`
**Concepts:** print, functions, `if __name__ == "__main__"`, while True, input(), break, f-strings, conditionals
**CS foundation:** control flow, tracing code by hand, counting steps (first look at Big-O)

### Stage 2 - The player ✓
**File:** `player.py`
**Concepts:** classes, `__init__`, self, methods, multi-file imports
**CS foundation:** state, objects and references, abstraction

### Stage 3 - The world ✓
**File:** `world.py`
**Concepts:** dictionaries, lists, Room class, state change (player moves between rooms)
**CS foundation:** hash maps vs lists (O(1) vs O(n) lookup), graphs (rooms are nodes, exits are edges)

### Stage 4 - The parser ✓
**File:** `parser.py`
**Concepts:** string splitting, multi-word commands ("go north"), returning structured data
**CS foundation:** string processing, tokenising, two pointers

### Stage 5 - The NPC and Mentor
**Files:** `npc.py`, `mentor.py`
**Concepts:** inheritance, base class, method overriding
**CS foundation:** polymorphism, trees and recursion (dialogue trees)

### Stage 6 - The challenge gym
**Directory:** `challenges/`
**Concepts:** modules, registries, automated tests, timing
- The mentor NPC gives challenges inside the game world
- Solving them unlocks new rooms/features

**The algorithms track** - in order, each one built into the game and then drilled:

| Step | Game feature | Algorithm / data structure |
|------|--------------|----------------------------|
| 6.1 | Retrace your steps, undo | Stacks |
| 6.2 | Spells with matching brackets | Stack parsing |
| 6.3 | Search and sort your loot | Binary search, merge sort, quicksort |
| 6.4 | Spot patterns in inscriptions | Hash map counting, two pointers, sliding window |
| 6.5 | Explore a maze | Recursion, depth-first search |
| 6.6 | Find the shortest way out | Queues, breadth-first search |
| 6.7 | Combination locks | Backtracking |
| 6.8 | Paths with different costs | Heaps, Dijkstra's algorithm |
| 6.9 | Fit treasure in a limited bag | Dynamic programming (knapsack) |
| 6.10 | Boss fight | Timed mixed set, patterns unlabelled |

### The degree track
The rest of an informal CS degree, also taught by building. Not yet scheduled into stages.

| Subject | Build it in the game |
|---------|----------------------|
| Data structures from scratch | Your own linked list, hash map, binary search tree, trie, union-find |
| Discrete maths | Logic-gate doors, counting and probability puzzles, proof by induction |
| How computers work | Binary, memory, a tiny virtual machine |
| Languages and compilers | Grow the parser into a small spell language |
| Operating systems | Processes, threads and locks: many NPCs acting at once |
| Networks | Two players connected over sockets |
| Databases | Save games, SQL, indexes, transactions |
| System design | Scale the game from 1 player to 1 million |

---

## Layer 2: Generated worlds

### Stage 7 - Branching dialogue
**File:** `dialogue.py`
**Concepts:** trees, state machines, loading data from files
- NPCs with scripted, branching conversations

### Stage 8 - Procedural generation
**Concepts:** randomness, seeds, generative content
- Rooms and puzzles that generate dynamically

---

## Layer 3: Visualisations as milestones

### Stage 9 - The map
**File:** `visualise.py`
**Concepts:** matplotlib or rich, graph of rooms and connections
- First visual reward - the world renders as a map

### Stage 10 - NPC relationship graph
- Timeline of events, game stats dashboard

---

## Multi-language expansion (future)

| Language   | Realm              | Ends with               |
|------------|--------------------|-------------------------|
| Python     | Core world         | World map               |
| JavaScript | UI realm           | Browser-based interface |
| Rust       | Performance realm  | Speed benchmark viz     |
| Go         | Networking realm   | Live multiplayer seed   |
| SQL        | Data realm         | Game stats dashboard    |

---

## Platform vision

**Target audience:** Everyone - adaptive difficulty from complete beginner to advanced.
Market gap: affordable, effective advanced-level coding practice. Nothing good exists at low cost.

**Aesthetic:** Conway's Game of Life - black on white, pure text, no decoration.
Complexity emerges from simple rules. The interface gets out of the way.

**Delivery:** Web-hosted. A terminal emulator in the browser.
The learner types. The world responds. No setup, no install, no friction.

**Adaptive difficulty:**
- Detects where the learner is struggling
- Mentor NPC adjusts challenge level dynamically
- Same world, different depths - a beginner and an advanced coder inhabit the same game

---

## Multiplayer vision

In a world of AI-generated code, human-to-human coding becomes scarce and valuable.
Multiplayer programming is the counter-move.

**Modes:**
- **Collaborative** - two learners build different rooms, their code must interface correctly
- **Competitive** - same challenge given to two players, first to solve it unlocks the door
- **Inheritance** - you receive another player's broken room and must fix it to progress
- **Spectator** - watch someone solve a challenge in real time

**Why this matters:**
The developer who can read unfamiliar code under pressure, debug it, and extend it becomes genuinely rare.
That's exactly the skill this game trains - and multiplayer makes it social, competitive, and visible.

**Technical home:** Go realm (networking) - live multiplayer seed is the milestone.

---

## Audio mode - Speak & Spell for code

The mentor speaks a challenge out loud. The learner types the solution. Audio feedback confirms correct/incorrect.

**Why it works:** Auditory pattern recognition - the same way musicians hear chord structures,
you learn to hear code patterns. "For loop over a list" triggers the muscle memory to type `for item in items:`.

**Modes:**
- **Listen and type** - hear the challenge, write the code
- **Commute mode** - audio-only challenges while travelling
- **Dictation mode** - speak the code, it validates (speech-to-code as training)
- **Accessibility** - full audio path for visually impaired learners

**Learner segment:** "Interview rust" - developers who knew this once and need it back.
Audio is passive reactivation. Hear the pattern on your commute, the muscle memory starts returning.

**Technical home:** JavaScript/Web Speech API layer - natural fit for the UI realm.

---

## Lessons and drills

Work in an empty folder called `my_game` (git ignores it), so you start from a blank file and not from the repo's own code.

Stages 1 and 2 are written. Each later stage's lessons are written as part of its milestone.

### Format
Each lesson follows this structure:
- **Concept** - what this teaches
- **Instruction** - what to type and where
- **Expected output** - what running it should produce
- **The why** - one short explanation of why this matters
- **Recall** - question before moving on (simulates tech test pressure)

### Stage 1 - The Loop

#### Lesson 1.1 - First output
**Concept:** print
**Instruction:** Create `main.py`. Type:
```python
print("You wake up in a dark room.")
```
Run: `python main.py`
**Expected output:**
```
You wake up in a dark room.
```
**The why:** Every program produces output. This is the smallest possible proof that your code runs.
**Recall:** What does `print()` do?

#### Lesson 1.2 - Functions
**Concept:** def, function calls, indentation
**Instruction:** Replace `main.py` with:
```python
def main():
    print("You wake up in a dark room.")

main()
```
**Expected output:** Same as before.
**The why:** Functions organise code into named blocks. `def main()` is where the story begins. Indentation is syntax in Python - get it wrong and it breaks.
**Recall:** What does indentation mean in Python?

#### Lesson 1.3 - The main guard
**Concept:** `if __name__ == "__main__"`
**Instruction:** Replace `main()` at the bottom with:
```python
if __name__ == "__main__":
    main()
```
**Expected output:** Same as before.
**The why:** This guard ensures `main()` only runs when the file is executed directly, not when imported by another file. Every Python file ends this way. Make it a reflex.
**Recall:** Why do we use `if __name__ == "__main__"`?

#### Lesson 1.4 - The game loop
**Concept:** while True, input(), strip(), lower(), break
**Instruction:** Replace `main.py` with:
```python
def main():
    print("You wake up in a dark room.")
    print("You can't remember how you got here.")

    while True:
        command = input("> ").strip().lower()

        if command == "quit":
            print("You close your eyes.")
            break

if __name__ == "__main__":
    main()
```
**Expected output:**
```
You wake up in a dark room.
You can't remember how you got here.
> quit
You close your eyes.
```
**The why:** `while True` is an infinite loop - the heartbeat of the game. `input()` pauses and waits. `.strip()` removes accidental whitespace. `.lower()` converts input to lowercase so comparisons are consistent. `break` exits the loop.
**Recall:** What does `.lower()` force you to do with all comparison strings?

#### Lesson 1.5 - Commands and the catch-all
**Concept:** elif, else, f-strings
**Instruction:** Add two blocks inside the loop, before quit:
```python
        if command == "look":
            print("Stone walls. A cold floor. A door to the north.")
        elif command == "quit":
            print("You close your eyes.")
            break
        else:
            print(f"You try to '{command}'. Nothing happens.")
```
**Expected output:** `look` describes the room. Unknown commands are caught gracefully.
**The why:** `elif` chains conditions in order. `else` catches everything unrecognised. The f-string embeds the variable directly into the output string using `{}`.
**Common bug:** If you write `"Look"` instead of `"look"` in the comparison, it silently fails to match because `.lower()` already converted the input. All comparisons must be lowercase.
**Recall:** What is an f-string and how do you embed a variable in one?

#### Stage 1 drills
Blank file, timer on, no looking back. Write down your time and beat it tomorrow.

**Drill 1A - FizzBuzz.** Using `while`, print the numbers 1 to 15. Print `Fizz` for multiples of 3, `Buzz` for multiples of 5, and `FizzBuzz` for multiples of both.
**New tool:** `a % b` gives the remainder of a division.
**Understand:** How many times does the loop run for 15? For `n`? That is O(n).

**Drill 1B - Halving.** Write `halvings(n)`: how many times can you halve `n` before you reach 1?
**New tools:** `//` divides and rounds down; `return` hands a value back.
**Check:**
```python
assert halvings(1) == 0
assert halvings(8) == 3
assert halvings(1000) == 9
```
**Understand:** Doubling `n` adds how many extra steps? That is O(log n), the secret behind binary search.

### Stage 2 - The Player

#### Lesson 2.1 - Your first class
**Concept:** class, `__init__`, self, methods
**Instruction:** Create `player.py`. Type:
```python
class Player:
    def __init__(self, name):
        self.name = name
        self.location = "dark room"

    def describe(self):
        print(f"You are {self.name}. You are in the {self.location}.")

player = Player("Seraphina")
player.describe()
```
Run: `python player.py`
**Expected output:**
```
You are Seraphina. You are in the dark room.
```
**The why:** A class is a blueprint. `__init__` is the constructor - it runs automatically when you create an instance. `self` refers to that specific instance, not the class in general. A function inside a class is called a method.
**Recall:** What is the difference between a class and an instance?

#### Lesson 2.2 - Connecting files
**Concept:** imports, removing test code
**Instruction:** Remove the last two lines from `player.py` (the test code). Then update `main.py`:
```python
from player import Player

def main():
    print("You wake up in a dark room.")
    print("You can't remember how you got here.")

    player = Player("Seraphina")

    while True:
        command = input("> ").strip().lower()

        if command == "look":
            print("Stone walls. A cold floor. A door to the north.")
        elif command == "who am i":
            player.describe()
        elif command == "quit":
            print("You close your eyes.")
            break
        else:
            print(f"You try to '{command}'. Nothing happens.")

if __name__ == "__main__":
    main()
```
**Expected output:** `who am i` now prints the player description.
**The why:** `from player import Player` pulls the class from another file. This is how real programs are structured - one file per concern. Test code (the lines you wrote to verify the class works) never lives in the final file.
**Recall:** Why do we remove the test lines from `player.py` before importing it?

#### Stage 2 drills
Blank file, timer on, no looking back.

**Drill 2A - Torch.** Write a `Torch` class that starts with some fuel. `burn()` uses 1 fuel, and fuel never drops below 0. `is_lit()` returns whether any fuel is left.
**Check:**
```python
torch = Torch(2)
assert torch.is_lit() == True
torch.burn()
torch.burn()
torch.burn()
assert torch.fuel == 0
assert torch.is_lit() == False
```

**Drill 2B - Two names, one object.** Predict the output before you run it (with your `Player` class in the same file):
```python
a = Player("Ada")
b = a
b.location = "corridor"
print(a.location)
```
**Understand:** Did `b = a` copy the player? Explain the answer out loud in one sentence.
