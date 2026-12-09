"""Emit one Friday-evening hotfix commit subject."""

import os
from pathlib import Path


# The revert is the fix; the timestamp is the confession.
SUBJECT = "revert: Fri 17:01 'tiny tweak' killed checkout; weekend un-cancelled"


def commit_subject() -> str:
    if not 1 <= len(SUBJECT) <= 100 or not SUBJECT.strip():
        raise ValueError("commit subject must be 1-100 non-blank characters")
    return SUBJECT


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        commit_subject() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
