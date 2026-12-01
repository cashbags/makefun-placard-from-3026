# DESIGN — Placard from 3026: charging cable

Chosen line (134 chars, 134 bytes, one sentence):

> Charging cable, braided nylon, c. 2026. Lent to visitors and never
> seen again, it migrated between households, seeking warmer pockets.

## Why this line

- **C1 wall card:** catalogue header first, exactly as all ten resolved
  placard winners open: "Object, material, c. YEAR." The frame is set
  in the first five words, before the joke starts.
- **C2 wit:** one absurd turn, stated as fact, never announced: the
  cable *migrated*. The biology reframe (wandering animal) matches
  the winners' mode ("believed to have hatched unaided", "The animals
  stayed") without copying any of them.
- **C3 specificity:** braided nylon; lent to visitors; never seen again
  — the concrete, universal 2026 habit of the borrowed charger that
  never comes home. "Seeking warmer pockets" names the motive in four
  words.
- **C4 deadpan:** flat label voice throughout. No "ironically", no
  "surprisingly", no wink, no address to the judge (the winners never
  address the judge; criterion 4 punishes winking).
- **C5 economy:** 134 chars, well inside the 130–180 target band and
  the 280 gate. No padding, no second thought, no trailing newline.

## Lane check (live titles, 7 submissions, 1 Dec 21:0x WIB)

Titles only; entry texts are withheld (sourceWithheld). Taken lanes:
drip coffee machine, television remote control, mirror ("Grand
Mirror"), plus three opaque titles ("Latent Oscillator", "Honest
Nucleus", "Placard from 3026"). Charger cable: zero live titles.
Avoided winner objects: pencil sharpener, sticky note, lanyard,
stapler, correction tape, scissors, pizza saver, car grab handle,
lint roller, smoke alarm.

## Tournament (6 finalists, round robin, 15 games)

Criteria in strict order (C1 wall card, C2 wit, C3 specificity,
C4 deadpan, C5 economy); first difference decides. Full texts in
CANDIDATES.md. Standings: charging cable 5–0; dish sponge 4–1;
doorbell camera 3–2; electric kettle 2–3; shopping bag 1–4;
microwave 0–5. The winner then beat the dish-sponge runner-up on C2
(migration is the sharper absurd turn than "retiring at last").

## Sparring vs the two #1 winners

- vs soni-agustiar (Augur's wheel, 169): ties C1 (both catalogue
  headers, both true wall cards); C2 loses by a hair — the wheel has
  a second turn, the porter's gift. C3 ties (cast zinc / corridor
  wall vs braided nylon / lent to visitors).
- vs zhangkaihua88 (scissors, 151): ties C1; ties C2 (migration vs
  "hatched unaided" — one biology turn each); C3 loses by a hair
  (the clamshell paradox is more particular than lending).
- Verdict: competitive with both #1s, within margin 1 on every
  criterion; no candidate dominated a 2,488-entry field's winner.

## Duplicate test vs all ten resolved winners

No shared mechanism or distinctive phrase. Migration/loss (a cable
that wanders off and never returns) differs from the scissors'
birth paradox ("hatched unaided") and the pizza saver's ritual altar;
"migrated between households, seeking warmer pockets" shares no
phrase with any winner text. "c. 2026." header follows the shared
label register, as every winner does.

## Program

`main.py` writes the fixed line to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR` if set), asserting the 1–280 gate, with no
trailing newline so the byte count stays minimal for the tie-break.
