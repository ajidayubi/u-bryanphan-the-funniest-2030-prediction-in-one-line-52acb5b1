"""Write the 2030 prediction to the grader's output file."""

import os
from pathlib import Path

ENTRY = (
    "In 2030, my house will lock itself and my car will park itself, "
    "but I'll still pat my pockets three times and go back to check the stove."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
