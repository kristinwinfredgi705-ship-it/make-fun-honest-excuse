"""Write one honest excuse for a missed deadline to the output file.

The competition asks for a single line: the excuse a person gives
their boss, honest enough that it might actually work. This one
confesses to the most recognisable form of deadline theatre there
is — spending days colour-coding a spreadsheet and bolding its title
because formatting felt like progress, while the numbers, the actual
work, stayed blank. It names the small cowardice behind the delay,
which makes it specific, relatable, and slightly too honest to be
safe: exactly the brief.

The line is fixed on every run: no network, no randomness, and
nothing read from disk. The output directory defaults to
``/output``, where the grader looks for ``entry.txt``. Setting
``MAKEFUN_OUTPUT_DIR`` redirects the write, which is how the line
is checked locally without touching ``/output``.
"""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARACTERS = 280

LINE = (
    "Sorry, I spent two days colour-coding the spreadsheet and "
    "bolding its title because formatting felt like progress, and "
    "only this morning admitted the numbers — the actual work — "
    "were still blank."
)


def check_line(line: str) -> None:
    """Refuse to ship a line that breaks the competition's limits."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line + "\n") > MAX_CHARACTERS:
        raise ValueError(f"entry exceeds {MAX_CHARACTERS} characters")


def main() -> None:
    """Validate the fixed line, then write it with one trailing newline."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
