"""Write one line: the excuse the Wi-Fi gave for dropping.

The line is a fixed, deterministic string in the router's own voice,
at most 200 characters, written to /output/entry.txt, the path the
competition harness reads. The directory is created first so the
program does not depend on the current working directory.
"""

from pathlib import Path

EXCUSE = (
    "I didn't drop the connection; I blinked red, counted 47 devices "
    "and your neighbour's microwave, and took a tiny emotional-support outage."
)


def check(line: str) -> str:
    """Fail loudly rather than emit a line outside the competition gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line:
        raise ValueError("the excuse must be one line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(EXCUSE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
