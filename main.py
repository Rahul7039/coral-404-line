"""One-Liner Laughs entry: prints one funny line and writes the identical
line to /output/entry.txt (program/v1 harness)."""

import os

LINE = "I asked the cloud where my files went. It said: 'Somewhere safe.' That's also what my mum said about my childhood toys."

# The gate requires 1-200 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 200
assert 1 <= len(LINE) <= MAX_CHARS, "LINE must be 1-200 characters"
assert LINE.strip(), "LINE must not be only whitespace"


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
