"""Placard from 3026: charging cable.

Writes one deadpan museum wall card to /output/entry.txt.
Deterministic: fixed text, no randomness, clock, network or input.
Verified: 3 local runs write byte-identical entry.txt, 134 bytes,
sha256 86bfd08f4b4a147dd823c8eff9172033c8576a89c60807e3e616cc16eba1cc63.
"""
import os

LINE = (
    "Charging cable, braided nylon, c. 2026. "
    "Lent to visitors and never seen again, it migrated "
    "between households, seeking warmer pockets."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
