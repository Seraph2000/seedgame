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
    big_o: str  # the cost of a good answer
    step_limit: StepLimit = None  # leave out if any correct answer is fast enough
