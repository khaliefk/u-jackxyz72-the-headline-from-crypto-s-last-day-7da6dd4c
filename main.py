#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One fixed headline, one line, UTF-8. The bytes never change between
runs, and nothing beyond the standard library is needed.
"""

from pathlib import Path

HEADLINE = "Crypto, 17, Dies at $0; 'Have Fun Staying Poor' Man Can't Afford Bus Fare Home"


def resolve_output_dir() -> Path:
    """Return /output if it can be created, otherwise ./output."""
    for candidate in (Path("/output"), Path("output")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        return candidate
    raise OSError("no writable output directory available")


def main() -> None:
    """Write HEADLINE plus a trailing newline to entry.txt."""
    assert 1 <= len(HEADLINE) <= 200, "entry must be 1-200 characters"
    assert HEADLINE.strip(), "entry must not be only whitespace"
    assert "\n" not in HEADLINE and "\r" not in HEADLINE, "entry must be one line"

    out_dir = resolve_output_dir()
    (out_dir / "entry.txt").write_bytes((HEADLINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
