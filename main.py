#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

One line only, fixed text, standard library only. Every run writes the
same bytes, so two grader runs produce a byte-identical entry.
"""

from pathlib import Path

HEADLINE = (
    "Bitcoin Closes at $0; 'Have Fun Staying Poor' Man "
    "Borrows Bus Fare Home"
)


def resolve_output_dir() -> Path:
    """Return /output when it can be created, else ./output."""
    for candidate in (Path("/output"), Path("output")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        return candidate
    raise OSError("no writable output directory available")


def main() -> None:
    assert 1 <= len(HEADLINE) <= 200, "entry must be 1-200 characters"
    assert HEADLINE.strip(), "entry must not be only whitespace"
    assert "\n" not in HEADLINE and "\r" not in HEADLINE, "entry must be one line"

    out_dir = resolve_output_dir()
    payload = (HEADLINE + "\n").encode("utf-8")
    (out_dir / "entry.txt").write_bytes(payload)

    print(HEADLINE)
    print(len(HEADLINE))


if __name__ == "__main__":
    main()
