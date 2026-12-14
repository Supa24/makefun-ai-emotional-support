"""One Line, Real Laughs: Life With AI Assistants entry.

Writes one single-sentence line to /output/entry.txt.
The joke: the assistant runs the calendar, the passwords and the
excuses, so the human is demoted to emotional support.
"""

from pathlib import Path

LINE = (
    "My AI assistant knows my calendar, my passwords, and my excuses — "
    "at this point I'm just its emotional support human."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
