#!/usr/bin/env python3
"""Print the wallet's one-line Yelp review and write it to the output dir."""
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    entry = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if "\n" in entry or "\r" in entry:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    if not entry or len(entry) > 199:
        print(f"entry must be 1-199 characters, got {len(entry)}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(entry + "\n", encoding="utf-8")
    out_file.chmod(0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
