"""Stage 1: loops, conditionals and counting steps.

Spoilers: the slow_ functions are correct answers, though not always fast
enough to pass.
"""

from challenges.base import Boss, Challenge, StepLimit


def slow_fizzbuzz(n):
    word = "Fizz" * (n % 3 == 0) + "Buzz" * (n % 5 == 0)
    return word or str(n)


def slow_halvings(n):
    return 0 if n <= 1 else 1 + slow_halvings(n // 2)


def slow_sum_to(n):
    return sum(range(n + 1))


def slow_is_prime(n):
    return sum(n % divisor == 0 for divisor in range(1, n + 1)) == 2


def slow_rune_sum(n):
    return sum(int(digit) for digit in str(n))


def slow_equal_piles(a, b):
    return max(size for size in range(1, min(a, b) + 1) if a % size == 0 and b % size == 0)


def slow_hailstone(n):
    return 0 if n == 1 else 1 + slow_hailstone(n // 2 if n % 2 == 0 else 3 * n + 1)


def slow_leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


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
        skill="conditions and remainders",
        big_o="O(1)",
        why="There is no loop. A big number takes the same few checks as a small one.",
        growth=(1001, 4001, 16001, 64001),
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
        skill="loops that shrink the problem",
        big_o="O(log n)",
        why=(
            "Every step throws away half of what's left, so making n 4 times bigger\n"
            "costs only 2 more halvings."
        ),
        growth=(1000, 4000, 16000, 64000),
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
        skill="replacing a loop with a formula",
        big_o="O(1)",
        why="A formula does the same bit of arithmetic however tall the staircase is.",
        growth=(1000, 4000, 16000, 64000),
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
        skill="stopping a loop early",
        big_o="O(√n)",
        why=(
            "Divisors come in pairs, like 3 x 12 = 36, and one of each pair is never\n"
            "bigger than the square root. So you can stop looking there."
        ),
        growth=(1009, 4001, 16001, 64007),  # primes, so the search never stops early
        step_limit=StepLimit((1_000_000_007,), True, 400_000),
    ),
]

RIDDLES = [
    Challenge(
        id="rune_sum",
        title="The Rune Lock",
        story=(
            "The lock shows a number. Write rune_sum(n), which returns its digits\n"
            "added together. 407 gives 11."
        ),
        function="rune_sum",
        cases=[((0,), 0), ((7,), 7), ((10,), 1), ((407,), 11), ((9999,), 36)],
        slow=slow_rune_sum,
        random_args=lambda rng: (rng.randint(0, 1_000_000),),
        skill="taking a number apart with % and //",
    ),
    Challenge(
        id="equal_piles",
        title="The Fair Merchant",
        story=(
            "You have a gold coins and b silver coins, at least 1 of each. Every pile\n"
            "must be one metal, all piles the same size, with no coins left over.\n"
            "Write equal_piles(a, b), which returns the biggest pile size that works.\n"
            "12 gold and 18 silver gives 6."
        ),
        function="equal_piles",
        cases=[((1, 1), 1), ((12, 18), 6), ((18, 12), 6), ((7, 5), 1), ((40, 40), 40), ((5, 100), 5)],
        slow=slow_equal_piles,
        random_args=lambda rng: (rng.randint(1, 60) * 6, rng.randint(1, 60) * 4),
        skill="looping over candidates with a condition",
    ),
    Challenge(
        id="hailstone",
        title="The Falling Stone",
        story=(
            "A stone starts at height n, 1 or more. If its height is even, it halves.\n"
            "If odd, it jumps to 3 times its height plus 1. Write hailstone(n), which\n"
            "returns how many moves it makes before it reaches 1. 6 takes 8 moves."
        ),
        function="hailstone",
        cases=[((1,), 0), ((2,), 1), ((3,), 7), ((6,), 8), ((27,), 111)],
        slow=slow_hailstone,
        random_args=lambda rng: (rng.randint(1, 5_000),),
        skill="while loops that run until something happens",
    ),
    Challenge(
        id="leap_year",
        title="The Broken Calendar",
        story=(
            "Write leap_year(year), which returns True or False. A year is a leap year\n"
            "if it divides by 4. But not if it divides by 100. Unless it divides by 400."
        ),
        function="leap_year",
        cases=[((2024,), True), ((2023,), False), ((1900,), False), ((2000,), True)],
        slow=slow_leap_year,
        random_args=lambda rng: (rng.choice([rng.randint(1, 3000), rng.randint(1, 30) * 100]),),
        skill="combining conditions in the right order",
    ),
]

BOSS = Boss(id="boss1", title="The Gatekeeper", riddles=RIDDLES, rounds=3, seconds=10 * 60)
