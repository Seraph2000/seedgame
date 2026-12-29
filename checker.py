"""Checks an answer by running it in its own process, with a time limit.

This protects the game from crashes and endless loops. It is not a security
sandbox: only check code you trust.
"""

import json
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

RUNNER = Path(__file__).with_name("runner.py")
TIME_LIMIT = 10  # seconds


@dataclass
class Result:
    status: str  # pass, wrong, slow, crash, timeout or missing
    message: str
    growth: list = field(default_factory=list)  # [n, steps] pairs, if it passed

    @property
    def passed(self):
        return self.status == "pass"


def check(answer_path, challenge_id, time_limit=TIME_LIMIT, registry="challenges"):
    answer_path = Path(answer_path).resolve()
    if not answer_path.is_file():
        return Result("missing", f"There is no file at {answer_path}.")

    with tempfile.TemporaryDirectory() as folder:
        result_path = Path(folder) / "result.json"
        command = [sys.executable, str(RUNNER), str(answer_path), challenge_id, str(result_path), registry]
        try:
            subprocess.run(
                command,
                timeout=time_limit,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            timed_out = False
        except subprocess.TimeoutExpired:
            timed_out = True

        try:
            result = Result(**json.loads(result_path.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            result = Result("running", "starting up")

    if result.status != "running":
        return result
    if timed_out:
        return Result(
            "timeout",
            f"Stopped after {time_limit} seconds while {result.message}. Is there a loop that never ends?",
        )
    return Result("crash", f"Python itself stopped while {result.message}.")


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python checker.py <challenge id> <answer file>")
    from challenges import ALL

    challenge_id, answer_path = sys.argv[1:]
    if challenge_id not in ALL:
        sys.exit(f"No challenge called {challenge_id}. Choose from: {', '.join(ALL)}")
    result = check(answer_path, challenge_id)
    print(f"{result.status.upper()}: {result.message}")
    sys.exit(0 if result.passed else 1)


if __name__ == "__main__":
    main()
