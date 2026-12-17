#!/usr/bin/env python3
"""Write the make.fun entry for the luxury vanilla coffee room scent recipe."""

import os
from pathlib import Path

ENTRY = """The Vanilla Hour — stovetop room scent

480 ml water + 60 ml to top up
18 g medium-roast coffee, coarse ground
1 vanilla bean (3 g), split, scraped, pod in
9 g orange peel (3 strips, pith off)
2 cardamom pods (0.4 g), crushed
1 cinnamon stick (3 g)
5 g dark brown sugar

1. All but sugar in a small saucepan; barest simmer, small bubbles at the edge, never a rolling boil.
2. Low, uncovered, 25 minutes. At minute 12 stir in sugar and the 60 ml water.
3. Let steam drift through the room; never let it boil dry.

Scent: toasted coffee and creamy vanilla lead together, neither shouting; orange lifts the top, cardamom and cinnamon warm the finish, sugar leaves a burnt-caramel edge — a hotel lounge after the last guest.

Room fragrance only, not for skin or drinking. Never leave unattended.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise SystemExit("entry.txt read-back does not match the entry")
    if not 1 <= len(written) <= 800:
        raise SystemExit(f"entry.txt has {len(written)} characters; expected 1-800")
    print(
        f"Wrote {output_path} ({len(written)} characters, within the "
        "1-800 limit; read-back verified)"
    )


if __name__ == "__main__":
    main()
