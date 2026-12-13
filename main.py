#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

Writes one line (1-200 chars): the 11:47 p.m. 'quick question?' ping,
the 9 a.m. deck presented as the boss's own, and the turn on the theft.
"""

import os

ENTRY = (
    "You pinged 'quick question?' at 11:47 p.m. on Friday, then presented "
    "my deck Monday as 'something I threw together' — the only thing you "
    "threw together was the theft."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
