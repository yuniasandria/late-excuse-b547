"""The funniest one-line excuse for being late.

Prints a single excuse, short enough to drop into a chat thread
without any follow-up explanation.
"""

EXCUSE = (
    "Running late: I held the door for one person and 23 followed "
    "like a conga line. I'm free now, six minutes away."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def build_excuse() -> str:
    """Return the excuse after a basic sanity check on its length."""
    line = EXCUSE.strip()
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(f"excuse must be {MIN_LENGTH}-{MAX_LENGTH} chars")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    if "  " in line:
        raise ValueError("excuse must not contain double spaces")
    assert line.endswith("."), "excuse should end with a full stop"
    return line


def main() -> None:
    print(build_excuse())


if __name__ == "__main__":
    main()
