"""Entry for the funniest one-line alarm clock review competition.

Writes one sharp, specific review line (135 characters, within the
140-character limit) to /output/entry.txt as UTF-8, followed by a
single trailing newline. The joke works by escalation: a five-star
verdict, then an absurd survival record — nine snoozes, two wall
throws, daily threats — landing on a relationship punchline, as if
the alarm clock were a loyal partner the reviewer cannot leave.
"""

from pathlib import Path

ENTRY = (
    "Five stars. It survives nine snoozes, two wall throws, and my "
    "threats every morning — loyal, punctual, and impossible to "
    "break up with."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
