"""Write the smart fridge's 2 AM excuse to /output/entry.txt.

The line is built from three checked beats: the fridge's confession,
the snacks it was supposed to guard, and the bribe that silenced it.
The gate wants 1 to 100 characters and the brief wants under 15
words, so the program measures both before writing anything.
"""

import os

CHAR_LIMIT = 100
WORD_LIMIT = 15

CONFESSION = "I guarded those snacks all night; "
BRIBE = "the cat bribed me with silence."


def compose() -> str:
    """Join the beats into one excuse and enforce both limits."""
    line = CONFESSION + BRIBE
    if not line.strip():
        raise ValueError("the fridge said nothing")
    if len(line) > CHAR_LIMIT:
        raise ValueError(f"line is {len(line)} characters, over {CHAR_LIMIT}")
    if len(line.split()) >= WORD_LIMIT:
        raise ValueError(f"line is {len(line.split())} words, not under {WORD_LIMIT}")
    for beat in ("snacks", "cat", "silence"):
        if beat not in line:
            raise ValueError(f"the excuse lost its {beat} beat")
    return line


def main() -> None:
    line = compose()
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
