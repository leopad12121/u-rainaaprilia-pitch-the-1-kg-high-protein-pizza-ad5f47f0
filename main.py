"""Write the one-line pitch for the 1 kg high-protein pizza to /output/entry.txt.

The pitch is a first-person cook's pitch: a whole kilo of pizza carrying
160 g of protein — 300 g Greek yoghurt folded into 300 g flour for the dough,
San Marzano sauce, 200 g chicken, 120 g mozzarella, 12 minutes in any home
oven at 250°C — with a crust that still crackles like the real thing,
because it is the real thing.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

PITCH = (
    "I make a whole kilo of pizza with 160 g of protein and zero protein "
    "powder: 300 g Greek yoghurt folded into 300 g flour, San Marzano sauce, "
    "200 g chicken, 120 g mozzarella, 12 minutes in any home oven at 250°C "
    "— and the crust still crackles like the real thing, because it is the "
    "real thing."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
