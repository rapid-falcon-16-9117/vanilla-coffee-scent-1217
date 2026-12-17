#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to entry.txt."""
import os
from pathlib import Path

RECIPE = """Vanilla-Coffee Simmer Scent
600 ml water; 30 g cracked coffee beans; 2 split vanilla pods (or 10 ml extract); 5 g cinnamon; 3 g orange peel, no pith; 2 g cloves; 10 g brown sugar; 1 g salt.
Check: 30+5+3+2+10+1=51 g in 600 ml (1:11.8).
1) All but extract, small pan; bare simmer, never boil. 2) Half-cover, lowest heat 45-60 min; +100 ml if under 400 ml. 3) Off heat, add extract if used. 4) Strain to heatproof bowl, near radiator (not on it). Re-simmer next day +200 ml.
Twist: salt+brown sugar = salted-caramel depth, cafe counter not candle shop.
Scent: roast coffee over creamy vanilla, orange lift, faint spice; sweet not sugary; medium room in ~20 min.
Safety: room scent only; never drink/skin; keep from children, pets, curtains, flame; never unattended; discard after 2 uses."""


def main() -> None:
    # Self-checks: gate length and the stated ingredient arithmetic.
    assert 1 <= len(RECIPE) <= 800, f"recipe is {len(RECIPE)} chars, gate is 1-800"
    assert 30 + 5 + 3 + 2 + 10 + 1 == 51
    assert "51 g in 600 ml (1:11.8)" in RECIPE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
