"""Runs one answer. checker.py starts this in a separate process.

Usage: runner.py <answer file> <challenge id> <result file> <registry module>

The result goes to a file, not to the screen, so an answer that prints can't
corrupt it. The file always says what is happening *now*: if this process is
killed or dies, checker.py can still see how far it got.
"""

import copy
import importlib
import json
import random
import sys
import traceback


RANDOM_CASES = 200
GROWTH_LIMIT = 1_000_000  # give up measuring beyond this many steps


class TooManySteps(BaseException):
    """Not an Exception, so an answer's own "except Exception" won't catch it."""


class StepCounter:
    """Counts each line of the player's file as it runs, and stops at a limit.

    Work hidden inside a built-in, such as sum() or sorted(), isn't counted.
    """

    def __init__(self, answer_path, limit):
        self.answer_path = answer_path
        self.limit = limit
        self.steps = 0

    def trace(self, frame, event, arg):
        if frame.f_code.co_filename != self.answer_path:
            return None
        if event == "line":
            self.steps += 1
            if self.steps > self.limit:
                raise TooManySteps
        return self.trace

    def __enter__(self):
        sys.settrace(self.trace)
        return self

    def __exit__(self, *error):
        sys.settrace(None)


class Failed(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def call_text(challenge, args):
    return f"{challenge.function}({', '.join(repr(arg) for arg in args)})"


def explain(error, answer_path):
    """Describe an error, with the line of the player's file it came from."""
    text = f"{type(error).__name__}: {error}" if str(error) else type(error).__name__
    lines = [f.lineno for f in traceback.extract_tb(error.__traceback__) if f.filename == answer_path]
    if isinstance(error, SyntaxError):
        lines = [error.lineno]
    return f"{text} (line {lines[-1]} of your file)" if lines and lines[-1] else text


def load(answer_path, challenge):
    """Run the player's file and return the function they wrote."""
    try:
        with open(answer_path, "rb") as file:
            code = compile(file.read(), answer_path, "exec")
        names = {"__name__": "answer"}
        exec(code, names)
    except BaseException as error:  # SystemExit too: an answer may call exit()
        raise Failed("crash", f"Your file didn't run. {explain(error, answer_path)}")

    function = names.get(challenge.function)
    if not callable(function):
        raise Failed("missing", f"I can't find a function called {challenge.function} in your file.")
    return function


def call(function, args, challenge, answer_path):
    try:
        # A copy, so an answer that changes its input can't spoil the message.
        return function(*copy.deepcopy(args))
    except TooManySteps:
        raise
    except BaseException as error:
        raise Failed("crash", f"{call_text(challenge, args)} crashed. {explain(error, answer_path)}")


def compare(got, expected, args, challenge):
    # The type matters: True == 1 and 2.0 == 2 in Python, but not here.
    if type(got) is type(expected) and got == expected:
        return
    message = f"{call_text(challenge, args)} should return {expected!r}, but yours returned {got!r}."
    if got is None:
        message += " Did you forget to return?"
    raise Failed("wrong", message)


def check(answer_path, challenge, progress):
    progress("running your file from top to bottom")
    function = load(answer_path, challenge)

    for args, expected in challenge.cases:
        progress(f"working out {call_text(challenge, args)}")
        compare(call(function, args, challenge, answer_path), expected, args, challenge)


    # Seeded, so the same answer always meets the same inputs.
    rng = random.Random(challenge.id)
    for _ in range(RANDOM_CASES):
        args = challenge.random_args(rng)
        progress(f"working out {call_text(challenge, args)}")
        expected = challenge.slow(*copy.deepcopy(args))
        compare(call(function, args, challenge, answer_path), expected, args, challenge)

    if challenge.step_limit:
        progress(f"counting steps for {call_text(challenge, challenge.step_limit.args)}")
        check_steps(function, challenge, answer_path)

    progress("measuring how your steps grow")
    return measure_growth(function, challenge, answer_path)


def check_steps(function, challenge, answer_path):
    limit = challenge.step_limit
    counter = StepCounter(answer_path, limit.steps)
    try:
        with counter:
            got = call(function, limit.args, challenge, answer_path)
    except TooManySteps:
        got = None
    # Look at the count as well: a bare "except:" could have hidden the error.
    if counter.steps > limit.steps:
        raise Failed(
            "slow",
            f"Your answers are right, but too slow. {call_text(challenge, limit.args)} "
            f"took more than {limit.steps:,} steps. Can you do less work?",
        )
    compare(got, limit.expected, limit.args, challenge)


def measure_growth(function, challenge, answer_path):
    """Count the steps this answer takes for each growth input: [[n, steps], ...]."""
    measured = []
    try:
        for n in challenge.growth:
            with StepCounter(answer_path, GROWTH_LIMIT) as counter:
                call(function, (n,), challenge, answer_path)
            measured.append([n, counter.steps])
    except (Failed, TooManySteps):
        return []  # only a teaching aid, so never fail an answer over it
    return measured


def main():
    answer_path, challenge_id, result_path, registry = sys.argv[1:]

    def write(status, message, growth=()):
        with open(result_path, "w", encoding="utf-8") as file:
            json.dump({"status": status, "message": message, "growth": growth}, file)

    challenge = importlib.import_module(registry).ALL[challenge_id]
    try:
        growth = check(answer_path, challenge, lambda doing: write("running", doing))
    except Failed as failure:
        write(failure.status, str(failure))
    else:
        write("pass", "Every check passed.", growth)


if __name__ == "__main__":
    main()
