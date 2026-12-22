# Kiln

> Kiln — a chubby pot-bellied creature sculpted from warm terracotta clay, CLAYMATION style, shaped like a rounded ceramic jar with stubby arms and legs. A spiral is pressed into its belly. Two small dark clay eyes and a simple pressed-in smile. A tiny clay lid tilted on its head like a hat. Visible thumbprints and sculpting marks, matte earthenware surface.

<p align="center">
  <img src="hero.gif" width="240" alt="Kiln idling">
</p>

| | |
|---|---|
| **style** | `clay` |
| **atlas** | 8 × 11 cells of 192×208 — `1536×2288`, `spriteVersionNumber: 2` |
| **chroma key** | `#00FFFF` (keyed to transparency, then despilled) |

## Every animation, and what plays it

| | lane | plays when | frames | sprite height |
|---|---|---|---|---|
| <img src="previews/idle.gif" width="76"> | `idle` | Codex is idle <br><sub>the default resting loop</sub> | 6 | 159px |
| <img src="previews/running-right.gif" width="76"> | `running-right` | **you drag it right** <br><sub>travels right with a walking cadence</sub> | 8 | 159px |
| <img src="previews/running-left.gif" width="76"> | `running-left` | **you drag it left** <br><sub>the mirror of running-right</sub> | 8 | 159px |
| <img src="previews/waving.gif" width="76"> | `waving` | greeting <br><sub>a friendly wave</sub> | 4 | 160px |
| <img src="previews/jumping.gif" width="76"> | `jumping` | **you hover it** <br><sub>crouch, spring, tuck, reach and land</sub> | 5 | 140px |
| <img src="previews/failed.gif" width="76"> | `failed` | Codex failed or was cancelled <br><sub>deflated, disappointed</sub> | 8 | 159px |
| <img src="previews/waiting.gif" width="76"> | `waiting` | Codex is blocked on you <br><sub>an expectant, asking pose</sub> | 6 | 159px |
| <img src="previews/running.gif" width="76"> | `running` | Codex is working / thinking <br><sub>focused effort — *not* foot-running</sub> | 6 | 160px |
| <img src="previews/review.gif" width="76"> | `review` | Codex is reviewing output <br><sub>leaning in, inspecting</sub> | 6 | 159px |

Rows 9 and 10 are the **16 look directions**: as you move your cursor, the pet's head turns to follow it, in 22.5° steps.

Kiln crouches into a spring, then tucks its clay feet and raises both arms. Its lid rocks
on the rim, and its feet open again to catch the ground. The apex rises 37 px above the starting
foot line and lands at that same line. The stamped spiral stays visible in all five poses.

## All 11 rows

<p align="center">
  <img src="contact-sheet.png" width="640" alt="contact sheet">
</p>

## Jump artwork and checks

The [five jump poses](jump-poses.webp) came from built-in ImageGen using Kiln's idle pose and original
jump strip as references. The brief kept its rounded terracotta shape, three-toed clay feet, belly
spiral, bead eyes, and little lidded smile. It called for a planted crouch, an upward stretch, a
feet-tucked apex, feet reaching down, and a cushioned landing. The lid stays in contact with the rim.

All five poses fit their cells and have one connected silhouette at the verification alpha threshold.
The other 83 cells match the original atlas pixel for pixel. The
[v2 validation report](validation.json) records the repaired atlas checksum.

[Original character art](base.png) · [Jump preview](previews/jumping.gif)

## Install

```bash
./install.sh --pet kiln
```

Then **Codex Settings → Appearance / Pets**, and `/pet` to wake it.

