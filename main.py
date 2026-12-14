"""One-line excuse for being late: writes the line to the entry output."""

import os

LINE = (
    "Running late: I held the door for one person and 23 followed "
    "like a conga line. I'm free now, six minutes away."
)


def output_path():
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_out and os.path.isdir(makefun_out):
        return os.path.join(makefun_out, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line must fit the 1-140 gate"
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
