"""Name the Final Boss: write one boss name to /output/entry.txt.

The name is fixed and deterministic: the same bytes on every run.
It is three words and 17 characters, inside the competition's
60-character gate. No network, no input, no randomness.
"""

NAME = "The Ninth Silence"

MIN_LEN = 1
MAX_LEN = 60


def main() -> None:
    text = NAME.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError("boss name must be 1 to 60 characters")
    if not text.strip():
        raise ValueError("boss name must not be only whitespace")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
