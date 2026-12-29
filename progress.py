"""Personal bests, saved as JSON so they survive between sessions."""

import json
import os
from pathlib import Path


class Progress:
    def __init__(self, path):
        self.path = Path(path)
        self.name = ""
        self.best = {}  # challenge or boss id -> fastest time in seconds
        self.load()

    def load(self):
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            self.name = str(data["name"])
            self.best = {str(key): float(seconds) for key, seconds in data["best"].items()}
        except FileNotFoundError:
            pass
        except (ValueError, KeyError, TypeError, AttributeError):
            # Unreadable: set it aside instead of overwriting it.
            os.replace(self.path, f"{self.path}.damaged")

    def save(self):
        # Write a new file, then swap it in, so a crash can't leave half a save.
        temporary = Path(f"{self.path}.new")
        temporary.write_text(json.dumps({"name": self.name, "best": self.best}, indent=2), encoding="utf-8")
        os.replace(temporary, self.path)

    def record(self, key, seconds):
        """Save a time if it's the fastest yet. Return the previous best, or None."""
        previous = self.best.get(key)
        if previous is None or seconds < previous:
            self.best[key] = seconds
            self.save()
        return previous
