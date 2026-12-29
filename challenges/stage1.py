"""Stage 1: loops, conditionals and counting steps."""

from challenges.base import Challenge

CHALLENGES = [
    Challenge(
        id="fizzbuzz",
        title="The Echoing Door",
        story=(
            "The door calls out a number. Write fizzbuzz(n), which returns:\n"
            '  "Fizz" if n divides by 3, "Buzz" if it divides by 5,\n'
            '  "FizzBuzz" if it divides by both, otherwise the number as text.\n'
            "Tools: a % b is the remainder of a division. return hands a value back."
        ),
        function="fizzbuzz",
        cases=[((1,), "1"), ((3,), "Fizz"), ((5,), "Buzz"), ((15,), "FizzBuzz"), ((98,), "98")],
    ),
    Challenge(
        id="halvings",
        title="The Shrinking Corridor",
        story=(
            "Each step halves the corridor, rounding down. Write halvings(n), which\n"
            "returns how many times you can halve n before you reach 1.\n"
            "Tool: a // b divides and rounds down."
        ),
        function="halvings",
        cases=[((1,), 0), ((2,), 1), ((3,), 1), ((8,), 3), ((1000,), 9)],
    ),
]
