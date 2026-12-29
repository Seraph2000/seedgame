from dataclasses import dataclass


@dataclass
class Challenge:
    id: str
    title: str
    story: str
    function: str  # the name the player's function must have
    cases: list  # (arguments, expected result) pairs, edge cases included
