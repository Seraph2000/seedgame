"""The mentor: a scripted character who sets challenges and times them."""

import random
import time
from pathlib import Path

import checker
from challenges import BOSSES, CHALLENGES

# Each cost, and what happens to the steps when n gets 4 times bigger.
BIG_O = {
    "O(1)": "the steps stay the same",
    "O(log n)": "the steps go up by the same small amount each time",
    "O(√n)": "the steps double",
    "O(n)": "the steps get 4 times bigger",
    "O(n²)": "the steps get 16 times bigger",
}
BIG_O_CHOICES = list(BIG_O)

BIG_O_HELP = """BIG O, IN PLAIN WORDS
Big O doesn't say how fast your code is. It says how the work GROWS when the
input grows. n is the size of the input.

When n gets 4 times bigger:
""" + "\n".join(f"  {name:<10} {effect}" for name, effect in BIG_O.items()) + """

In your code, look for:
  no loop at all                          usually O(1)
  a loop that halves what's left          O(log n)
  a loop that stops at the square root    O(√n)
  a loop over everything                  O(n)
  a loop over everything, inside another  O(n²)

Only the shape matters, so 3n + 5 steps is still just O(n).
Beware: built-ins like sum() and sorted() have loops hidden inside them."""


def clock_text(seconds):
    minutes, seconds = divmod(int(seconds), 60)
    return f"{minutes}:{seconds:02}"


class Mentor:
    def __init__(self, progress, answers, check=checker.check, clock=time.perf_counter, rng=None):
        self.progress = progress
        self.answers = Path(answers)
        self.check_answer = check
        self.clock = clock
        self.rng = rng or random.Random()
        self.challenge = None  # the one being attempted
        self.started = 0
        self.boss = None  # the boss being fought
        self.riddles = []  # riddles still to come in the fight
        self.question = None  # the challenge whose Big-O was just asked
        self.growth = []  # [n, steps] pairs measured from the player's last answer

    def talk(self):
        lines = ['The mentor looks up. "Pick a challenge. The clock starts when you do."', ""]
        for challenge in CHALLENGES.values():
            lines.append(f"  try {challenge.id:<10} {challenge.title:<26} {self.best_text(challenge.id)}")
        for boss in BOSSES.values():
            lines.append(f"  boss {'':<9} {boss.title:<26} {self.best_text(boss.id)}")
        return "\n".join(lines)

    def best_text(self, key):
        best = self.progress.best.get(key)
        return "not beaten yet" if best is None else f"best {clock_text(best)}"

    def start(self, challenge_id):
        if self.challenge:
            return f"You're already facing {self.challenge.title}. Use 'check' or 'give up'."
        if challenge_id not in CHALLENGES:
            return f"Try what? Choose from: {', '.join(CHALLENGES)}."
        self.question = None
        self.started = self.clock()
        return self.present(CHALLENGES[challenge_id])

    def fight(self):
        if self.challenge:
            return f"You're already facing {self.challenge.title}. Use 'check' or 'give up'."
        self.question = None
        self.boss = BOSSES["boss1"]
        self.riddles = self.rng.sample(self.boss.riddles, self.boss.rounds)
        self.started = self.clock()
        intro = (
            f"{self.boss.title.upper()} blocks your path.\n"
            f"{self.boss.rounds} riddles. {clock_text(self.boss.seconds)} on the clock. No hints.\n\n"
        )
        return intro + self.present(self.riddles.pop(0))

    def present(self, challenge):
        self.challenge = challenge
        path = self.blank_file(challenge)
        return (
            f"{challenge.title.upper()}\n{challenge.story}\n\n"
            f"Write your answer in this blank file, save it, then type 'check':\n  {path}"
        )

    def path(self, challenge):
        return self.answers / f"{challenge.id}.py"

    def blank_file(self, challenge):
        """Start from blank every time, keeping any earlier answer in answers/old."""
        path = self.path(challenge)
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes().strip():
            old = self.answers / "old"
            old.mkdir(exist_ok=True)
            number = 1
            while (old / f"{challenge.id}-{number}.py").exists():
                number += 1
            path.replace(old / f"{challenge.id}-{number}.py")
        path.touch()
        return path.resolve()

    def check(self):
        if not self.challenge:
            return "There is nothing to check. Find the mentor and 'try' a challenge."
        # Stop the clock first: the player shouldn't pay for our checking time.
        elapsed = self.clock() - self.started
        if self.boss and elapsed > self.boss.seconds:
            return self.lose()

        challenge = self.challenge
        result = self.check_answer(self.path(challenge), challenge.id)
        checking = self.clock() - self.started - elapsed
        self.started += checking

        if not result.passed:
            return f"Not yet. {result.message}\nThe clock is at {clock_text(elapsed)}."
        if self.boss:
            return self.next_riddle(elapsed)

        self.challenge = None
        self.question = challenge
        self.growth = result.growth
        return f"{self.win_text(challenge.id, elapsed)}\n\n{self.ask()}"

    def win_text(self, key, elapsed):
        previous = self.progress.record(key, elapsed)
        if previous is None:
            return f"Solved in {clock_text(elapsed)}. That's your first time on the board."
        if elapsed < previous:
            return f"Solved in {clock_text(elapsed)}. A new personal best! It was {clock_text(previous)}."
        return f"Solved in {clock_text(elapsed)}. Your best is still {clock_text(previous)}."

    def next_riddle(self, elapsed):
        if self.riddles:
            left = clock_text(self.boss.seconds - elapsed)
            return f"The riddle cracks. {left} left.\n\n{self.present(self.riddles.pop(0))}"
        boss = self.boss
        self.clear()
        return f"{boss.title} crumbles to dust.\n{self.win_text(boss.id, elapsed)}"

    def lose(self):
        text = (
            f"Time's up. {self.boss.title} still stands.\n"
            f"The riddle that held you: {self.challenge.title}. Skill to practise: {self.challenge.skill}.\n"
            "Nothing is lost. Come back for a rematch: the riddles are drawn again each time."
        )
        self.clear()
        return text

    def give_up(self):
        if not self.challenge:
            return "There is nothing to give up on."
        self.clear()
        return "You step back. Your file is still there, and so is the challenge."

    def clear(self):
        self.challenge = None
        self.boss = None
        self.riddles = []

    def growth_text(self):
        if not self.growth:
            return ""
        rows = "\n".join(f"  n = {n:<8,} {steps:>6,} step{'' if steps == 1 else 's'}" for n, steps in self.growth)
        return f"I counted the lines your code ran as n got about 4 times bigger each time:\n{rows}\n\n"

    def ask(self):
        choices = "\n".join(f"  answer {i}   {choice}" for i, choice in enumerate(BIG_O_CHOICES, 1))
        return (
            f"{self.growth_text()}How does the work in a good answer grow?\n{choices}\n"
            "Not sure? Type 'big o' for a plain guide."
        )

    def answer(self, choice):
        if not self.question:
            return "Nobody asked you anything."
        if choice not in [str(i) for i in range(1, len(BIG_O_CHOICES) + 1)]:
            return self.ask()
        guess = BIG_O_CHOICES[int(choice) - 1]
        if guess != self.question.big_o:
            return (
                f"Not quite. {guess} would mean that when n gets 4 times bigger, {BIG_O[guess]}.\n"
                "Does that match your code? Try again, or type 'big o' for a plain guide."
            )
        text = (
            f"Yes, {guess}: when n gets 4 times bigger, {BIG_O[guess]}.\n"
            f"{self.question.why}\nNow say why in your own words, out loud."
        )
        self.question = None
        return text
