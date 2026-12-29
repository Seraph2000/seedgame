from dataclasses import dataclass
from typing import Callable


@dataclass
class StepLimit:
    """One big input, and the most steps a fast enough answer needs for it."""

    args: tuple
    expected: object
    steps: int


@dataclass
class Challenge:
    id: str
    title: str
    story: str
    function: str  # the name the player's function must have
    cases: list  # (arguments, expected result) pairs, edge cases included
    slow: Callable  # obviously correct, however slow: random cases are compared with it
    random_args: Callable  # takes a random.Random, returns one set of arguments
    skill: str  # what it practises, in plain words
    big_o: str = None  # the cost of a good answer; boss riddles don't ask
    why: str = ""  # why it has that cost, in one or two plain sentences
    growth: tuple = ()  # inputs, each about 4 times the last, to show how steps grow
    step_limit: StepLimit = None  # leave out if any correct answer is fast enough


@dataclass
class Boss:
    id: str
    title: str
    riddles: list  # the pool of challenges to draw from
    rounds: int  # how many are drawn for one fight
    seconds: int
