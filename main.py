"""Write one bathroom-mirror note line to entry.txt.

Drafts considered:
1. "Morning, love — coffee's on, your keys are by the door, and for the
   record, bedhead suits you. Go get 'em."
   Warm and specific, but the joke is gentle rather than funny at a glance.
2. "Hey gorgeous: brush, coffee, keys, world domination — in that order.
   I'm rooting for you from the couch."
   Funny and voiced, but a touch more quip than care; less of a hug.
3. "Objects in mirror are more loved than they appear. Coffee's on, keys
   by the door — go get 'em, gorgeous."
   Picked, lightly revised from a longer draft: the car-mirror warning
   twist is mirror-specific and lands instantly, "more loved than they
   appear" is the warmth, and coffee/keys make it a real note from a real
   person who has actually done something for your morning — not a
   motivational poster.
"""

import os
from pathlib import Path

NOTE = (
    "Objects in mirror are more loved than they appear. "
    "Coffee's on, keys by the door — go get 'em, gorgeous."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
