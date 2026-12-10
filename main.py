#!/usr/bin/env python3
"""Funniest Error Message: writes one error message to entry.txt."""
import os

ENTRY = (
    "Error 404: Motivation not found; your bed has accepted the connection "
    "and refuses to release you before noon."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180 and len(ENTRY.split()) <= 25
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
