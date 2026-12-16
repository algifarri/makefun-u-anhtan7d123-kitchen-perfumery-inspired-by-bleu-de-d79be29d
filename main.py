# SPDX-License-Identifier: MIT
"""Write the Bleu-style kitchen perfume recipe to /output/entry.txt.

Deterministic and stdlib-only: the same recipe on every run, with no
trailing newline, so the gate sees one text under the 800-character cap.
The seven note weights add up to exactly 10.0g (top 2.2g, heart 2.6g,
base 5.2g); the 40g of perfumer's alcohol is stated separately, so
the finished blend is 50g at 20% oils.
"""

import os
from pathlib import Path

ENTRY = (
    "Bleu-style kitchen perfume (10.0g oils)\n"
    "Top: lemon 1.8g, mint 0.4g\n"
    "Heart: grapefruit 2.0g, ginger 0.6g\n"
    "Base: cedarwood 2.4g, sandalwood 2.0g, incense 0.8g\n"
    "1. Weigh the base oils into a clean dark glass bottle, then add "
    "the heart, then the top. Swirl after each layer.\n"
    "2. Add 40g perfumer's alcohol, cap, and shake gently for 30 seconds.\n"
    "3. Rest 2 weeks in a cool, dark cupboard, shaking gently once a "
    "day for the first week. Store capped, away from heat and sun.\n"
    "Patch test first: dab one drop of the finished, diluted blend on "
    "your inner forearm, wait 24 hours, and do not use it if skin "
    "turns red or itchy."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
