"""Writes the load-bearing excuse to /output/entry.txt.

Gate: UTF-8 text, 1-200 characters, one line.
"""

import os
from pathlib import Path

ENTRY = (
    "I routed admin resets to Maya's personal phone just for the "
    "weekend; now her number unlocks billing, deploys and the audit "
    "vault \u2014 pull that \"temporary\" fix and nobody can log in, "
    "including me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY, "one line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"[{len(ENTRY)} chars -> {target}]")


if __name__ == "__main__":
    main()
