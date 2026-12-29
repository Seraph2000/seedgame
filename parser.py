def parse(command):
    parts = command.strip().lower().split()

    if not parts:
        return ("", "")
    
    verb = parts[0]
    rest = " ".join(parts[1:])

    return (verb, rest)


if __name__ == "__main__":
    print(parse("go north"))
    print(parse("look"))
    print(parse("pick up torch"))
    