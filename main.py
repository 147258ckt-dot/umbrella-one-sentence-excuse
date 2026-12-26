"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import pathlib

EXCUSE = (
    "In my defense, I signed up for vertical rain, not a sideways gust, "
    "a passing bus, and you sprinting for a 9am meeting like I was a parachute."
)

ENTRY_NAME = "entry.txt"


def write_entry() -> None:
    # The grader reads this file, so keep it world-readable below.
    target = pathlib.Path("/output") / ENTRY_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()
