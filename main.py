#!/usr/bin/env python3
"""Beginner kitchen-table perfume inspired by Santal 33's public notes.

Writes one recipe (<=1000 chars) to /output/entry.txt. Deterministic,
stdlib only, no network.
"""
import os

# (ingredient, grams) for a 100 g batch. Potent materials are used as
# 10% dilutions in DPG so a kitchen scale can weigh them accurately.
RECIPE = [
    ("perfumer's alcohol 96%", 80.0),
    ("sandalwood oil", 5.0),
    ("ambroxan 10% in DPG", 4.0),
    ("cedarwood Atlas oil", 3.0),
    ("DPG (dipropylene glycol)", 2.0),
    ("alpha-ionone (violet)", 2.0),
    ("orris root 10% in DPG (iris)", 1.5),
    ("cypriol oil (papyrus)", 1.2),
    ("cardamom oil", 0.8),
    ("isobutyl quinoline 10% in DPG (leather)", 0.5),
]

ENTRY = """Santal 33 at the Kitchen Table (inspired-by, not a replica)
100 g batch; kitchen scale (0.1 g), beaker + amber bottle:
80.0 g perfumer's alcohol 96%; 5.0 g sandalwood oil; 4.0 g ambroxan 10% in DPG; 3.0 g cedarwood Atlas oil; 2.0 g DPG; 2.0 g alpha-ionone (violet); 1.5 g orris root 10% in DPG (iris); 1.2 g cypriol oil (papyrus); 0.8 g cardamom oil; 0.5 g isobutyl quinoline 10% in DPG (leather). Total 100.0 g.
Method: weigh DPG dilutions + ambroxan first, stir clear. Add sandalwood, cedar, cypriol, ionone, then cardamom + leather last (strongest). Add alcohol slowly, stir 2 min, funnel into bottle.
Macerate/cure: cap, dark/cool 4 weeks; shake daily week 1, then weekly. Chill 48 h, coffee-filter, rest 1 week. Cardamom softens as sandalwood, iris, ambrox melt together.
Safety: patch-test inside the elbow, wait 24 h; stop if it itches/reddens. Flammable: keep from flame, eyes, broken skin, children. Check supplier SDS/IFRA limits; personal use only, never sell under the Le Labo name."""


def main():
    assert abs(sum(g for _, g in RECIPE) - 100.0) < 1e-9
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents, never the mounted folder itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
