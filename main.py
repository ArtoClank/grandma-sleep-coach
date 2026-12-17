"""Explain Your Job to Grandma in One Line entry.

Writes exactly one sentence (21 words, 117 characters) to
/output/entry.txt, creating /output first if needed.
"""

import os

LINE = (
    "I'm a sleep coach, Grandma: grown-ups pay me to say "
    "'no coffee, lights out, bedtime' — your rules, now with invoices."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
