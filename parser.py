def parse(command):
    """Split a command into a verb and the rest: "go north" -> ("go", "north")."""
    parts = command.strip().lower().split()

    if not parts:
        return ("", "")

    verb = parts[0]
    rest = " ".join(parts[1:])

    return (verb, rest)
