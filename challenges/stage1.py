"""Stage 1: loops, conditionals and counting steps.

Spoilers: the slow_ functions are correct answers, though not always fast
enough to pass.
"""

from challenges.base import Challenge, StepLimit


def slow_fizzbuzz(n):
    word = "Fizz" * (n % 3 == 0) + "Buzz" * (n % 5 == 0)
    return word or str(n)


def slow_halvings(n):
    return 0 if n <= 1 else 1 + slow_halvings(n // 2)


def slow_sum_to(n):
    return sum(range(n + 1))


def slow_is_prime(n):
    return sum(n % divisor == 0 for divisor in range(1, n + 1)) == 2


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
        slow=slow_fizzbuzz,
        random_args=lambda rng: (rng.randint(1, 10_000),),
        big_o="O(1)",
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
        slow=slow_halvings,
        random_args=lambda rng: (rng.randint(1, 1_000_000),),
        big_o="O(log n)",
        step_limit=StepLimit((1_000_000_000,), 29, 500),
    ),
    Challenge(
        id="sum_to",
        title="The Staircase of Coins",
        story=(
            "Step 1 holds 1 coin, step 2 holds 2 coins, and so on. Write sum_to(n),\n"
            "which returns the total number of coins on n steps.\n"
            "Get it right with a loop first. Then find a way that needs no loop:\n"
            "try adding the first step to the last, the second to the second last..."
        ),
        function="sum_to",
        cases=[((0,), 0), ((1,), 1), ((4,), 10), ((100,), 5050)],
        slow=slow_sum_to,
        random_args=lambda rng: (rng.randint(0, 2_000),),
        big_o="O(1)",
        step_limit=StepLimit((1_000_000,), 500_000_500_000, 100),
    ),
    Challenge(
        id="is_prime",
        title="The Lonely Number",
        story=(
            "A prime divides only by 1 and itself. Write is_prime(n), which returns\n"
            "True or False. 1 is not a prime.\n"
            "Get it right first. Then ask: how far do you really need to look?"
        ),
        function="is_prime",
        cases=[((1,), False), ((2,), True), ((3,), True), ((4,), False), ((25,), False), ((97,), True)],
        slow=slow_is_prime,
        random_args=lambda rng: (rng.randint(1, 3_000),),
        big_o="O(√n)",
        step_limit=StepLimit((1_000_000_007,), True, 400_000),
    ),
]
