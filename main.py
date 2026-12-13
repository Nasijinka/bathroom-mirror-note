"""Write one bathroom-mirror note line to entry.txt.

Revision notes (warmth / wit / voice):
The previous draft ended "go get 'em, gorgeous" — warm, but a generic
cheer anyone could stick on any mirror. This rewrite keeps the strongest
idea, the car-mirror warning twisted into "more loved than they appear"
(mirror-specific, lands at a glance, and is the warmth in one phrase),
then makes the rest sound like one particular person who was actually
up before you: coffee already hot, keys already by the door. The closing
beat is new — reassuring you about your bedhead is funnier and more
intimate than a pep talk, because it's exactly what you're frowning at
in the mirror when you read it, and it says "I saw you like this and
I'm still on your side" without turning into a motivational poster.
"""

import os
from pathlib import Path

NOTE = (
    "Objects in mirror are more loved than they appear. "
    "Coffee's hot, keys by the door, and yes, gorgeous, that bedhead is working."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
