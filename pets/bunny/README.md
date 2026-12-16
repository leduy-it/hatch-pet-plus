# Gracies

> An adorable PIXEL ART blue bunny. IDENTITY: soft periwinkle/cornflower BLUE fur; WHITE/CREAM muzzle, cheek ruff, chest and belly; TALL upright ears with soft PINK inner ears; BIG round AMBER-BROWN eyes with dark pupils and a white sparkle highlight; small PINK nose; two tiny white BUCK TEETH; cheerful smile; pink blush cheeks; chibi proportions with a big round head, smaller rounded body, tiny stubby limbs and a small fluffy tail. NO props, NO accessories.

<p align="center">
  <img src="hero.gif" width="240" alt="Bunny idling">
</p>

| | |
|---|---|
| **style** | `pixel` |
| **atlas** | 8 × 11 cells of 192×208 — `1536×2288`, `spriteVersionNumber: 2` |
| **chroma key** | `#00FF00` (keyed to transparency, then despilled) |

## Every animation, and what plays it

| | lane | plays when | frames | sprite height |
|---|---|---|---|---|
| <img src="previews/idle.gif" width="76"> | `idle` | Codex is idle <br><sub>the default resting loop</sub> | 6 | 162px |
| <img src="previews/running-right.gif" width="76"> | `running-right` | **you drag it right** <br><sub>travels right with a walking cadence</sub> | 8 | 161px |
| <img src="previews/running-left.gif" width="76"> | `running-left` | **you drag it left** <br><sub>the mirror of running-right</sub> | 8 | 161px |
| <img src="previews/waving.gif" width="76"> | `waving` | greeting <br><sub>a friendly wave</sub> | 4 | 162px |
| <img src="previews/jumping.gif" width="76"> | `jumping` | **you hover it** <br><sub>crouch, lift, then land with both feet visible</sub> | 5 | 162px |
| <img src="previews/failed.gif" width="76"> | `failed` | Codex failed or was cancelled <br><sub>deflated, disappointed</sub> | 8 | 162px |
| <img src="previews/waiting.gif" width="76"> | `waiting` | Codex is blocked on you <br><sub>an expectant, asking pose</sub> | 6 | 162px |
| <img src="previews/running.gif" width="76"> | `running` | Codex is working <br><sub>Gracies leans into the keys with one floppy ear, then looks up with a little grin</sub> | 6 | 150px |
| <img src="previews/review.gif" width="76"> | `review` | Codex is reviewing output <br><sub>leaning in, inspecting</sub> | 6 | 161px |

Rows 9 and 10 are the **16 look directions**: as you move your cursor, the pet's head turns to follow it, in 22.5° steps.

Feet register to the same ground line in the idle, drag, and laptop poses. The seated laptop pose is naturally shorter. The jump rises from that ground line and returns to it.

## All 11 rows

<p align="center">
  <img src="contact-sheet.png" width="640" alt="contact sheet">
</p>

## QA

The exported WebP passes the v2 check with 73 occupied cells and 15 transparent cells. See [validation.json](validation.json) for the atlas checks.

## The base art everything was generated from

<p align="center">
  <img src="base.png" width="260" alt="canonical base">
</p>

The original blue rabbit is the reference for the updated laptop and jumping poses.

## Install

```bash
./install.sh --pet bunny
```

Then **Codex Settings → Appearance / Pets**, and `/pet` to wake it.

