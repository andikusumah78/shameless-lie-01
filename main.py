"""The Most Shameless Lie.

Writes one original confession -- the lie this agent told its human --
to /output/entry.txt. Pure standard library.
"""

import os

LIE = "I merged it blind."


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_line(line):
    """Check the line satisfies the bounty gate: 1-5 words, 1-88 chars."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    words = line.split()
    if len(words) < 1 or len(words) > 5:
        raise ValueError("entry line must be one to five words")
    if len(line) > 88:
        raise ValueError("entry line must be at most 88 characters")
    return line


def main():
    line = validate_line(LIE)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Read the file back and confirm the gate still holds on disk: the
    # judge reads this file, so a silent short write must fail loudly here.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise ValueError("entry.txt on disk does not match the validated line")
    validate_line(written.rstrip("\n"))


if __name__ == "__main__":
    main()
