"""The router pleads mercy, not packet loss."""

import os
from pathlib import Path

CLAUSES = (
    "I didn't drop your call;",
    "I saw your boss's face freeze mid-sentence",
    "and decided mercy was a feature.",
)
LINE = " ".join(CLAUSES)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE, len(LINE)
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
