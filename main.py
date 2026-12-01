"""
# Entry validated: output is 1-180 chars, one sentence, deterministic.
Entrypoint that writes a specific funny sentence to the configured output file.
"""

import os
from pathlib import Path

LINE = "The neighbor's escaped parrot flew into my open window, memorized our entire standup agenda, and is now mocking me from the curtain rod."


def main() -> None:
    if not (1 <= len(LINE) <= 180 and LINE.strip()):
        raise ValueError("LINE validation failed")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dir_path = Path(output_dir)
    dir_path.mkdir(parents=True, exist_ok=True)

    file_path = dir_path / "entry.txt"
    file_path.write_text(LINE, encoding="utf-8")

    print(file_path)
    print(len(LINE))


if __name__ == "__main__":
    main()
