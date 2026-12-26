#!/usr/bin/env python3
"""Both Hands at 9, Ring Stain at 3 -- the mug texts back.

One text message (<=160 chars) from an empty desk mug at 3 PM begging
for a refill. The joke is a tiny relationship arc: cherished with both
hands in the morning, demoted to a ring stain by mid-afternoon, and
willing to forgive everything for one refill -- with the coaster as
the witness who saw the neglect. Every clause earns its characters:
setup (9 a.m.), fall (ring stain with a handle), plea (refill me),
punchline (the coaster saw everything).
"""

import os

TEXT = (
    "9 a.m. you held me with both hands. By 3 I'm just a ring stain "
    "with a handle. Refill me and I'll pretend this never happened. "
    "The coaster saw everything."
)

LIMIT = 160


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text, 1..160 characters, not blank."""
    if not text.strip():
        raise ValueError("entry text is blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry text is {len(text)} chars, limit {LIMIT}")
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(text: str) -> str:
    """Write to /output/entry.txt, falling back beside this file.

    The grader mounts /output; on a plain laptop that path may not be
    writable, so fall back to ./output/entry.txt next to main.py and
    report which path was used instead of crashing.
    """
    for target in ("/output/entry.txt",
                   os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(text)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def self_check(text: str) -> None:
    """Cheap sanity checks mirroring the brief, run before writing."""
    lowered = text.lower()
    assert "refill" in lowered, "the mug must beg for a refill"
    assert "3" in text, "the 3 PM moment must be on the page"
    assert len(text.split()) >= 15, "too thin to carry a punchline"


def main() -> None:
    text = validate(TEXT)
    self_check(text)
    path = write_entry(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
