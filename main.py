"""One-line alarm clock review entry."""

import os
from pathlib import Path


REVIEW_PARTS = (
    "★★★★★ Woke Maya at 6:00, the baby at 6:01, and me at 6:47",
    "my $18 alarm clearly has a favorite, and it isn't me.",
)


def compose():
    line = " — ".join(REVIEW_PARTS)
    assert len(line) <= 140, len(line)
    return line


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    line = compose()
    emit(line)
    print(line)
