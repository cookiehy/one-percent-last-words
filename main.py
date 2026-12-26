"""One percent, one last line.

The phone spends its last percent confessing: it waited for the
charger, read the group chat, and was never really on its way.
The line is 135 characters, under the 159-character limit.
"""

import os
from pathlib import Path

LINE = (
    "This is my last percent: tell the charger I waited, tell the "
    "group chat I read everything, and please — I was never really "
    "'on my way'."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
