#!/usr/bin/env python3
"""Write the Kitchen Perfumery inspired-by Black Opium entry text."""

import os
import sys
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired-By Black Opium (30.0g)

Beginner recipe, public notes only, not proprietary. Top: pear, pink pepper, orange blossom; heart: black coffee, jasmine; base: vanilla, patchouli, cedar.

Weigh (0.1g scale) into clean glass bottle:
95% perfumer's ethanol 23.5g
vanilla extract 2.0g
black coffee tincture 1.5g
jasmine absolute (10%) 0.8g
orange blossom absolute (10%) 0.7g
pear fragrance oil 0.6g
patchouli oil 0.4g
pink pepper oil 0.3g
cedarwood oil 0.2g
Total: 30.0g.

Mix ventilated: ethanol, then vanilla/coffee, jasmine/orange blossom, then pear, pink pepper, patchouli, cedar, swirling each time. Cap, date-label, shake 1 minute. Dark/cool, shake daily, macerate 14 days, rest 3. Strain if cloudy into spray bottle.

Safety: skin-safe materials only, within supplier limits. Flammable; away from flame, eyes, children; do not ingest. Patch test inner elbow 24 hours; stop if red/itchy. Avoid broken/sensitive skin; spray sparingly.
"""


def main() -> None:
    if len(sys.argv) > 1:
        output = Path(sys.argv[1])
    else:
        output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
