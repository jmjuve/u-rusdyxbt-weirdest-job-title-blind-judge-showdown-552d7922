#!/usr/bin/env python3
"""Write one original weird job title to entry.txt.

The title: a Director of Strategic Napping in the Department of
Mondays — a real-sounding job with one hilariously specific twist.
Deterministic: the same output on every run.
Standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = "Director of Strategic Napping, Department of Mondays"

MAX_CHARS = 60


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify the written file round-trips exactly.
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError(f"entry.txt round-trip check failed for {out_path}")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
