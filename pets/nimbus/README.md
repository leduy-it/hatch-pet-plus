# Nimbus

Nimbus is a little cumulus cloud with a swept curl, pink cheeks, and two blue feet. At work, Nimbus checks a pocket forecast gauge, taps the middle droplet, and smiles when the reading settles.

<p align="center">
  <img src="hero.gif" width="240" alt="Nimbus idling">
</p>

| | |
|---|---|
| **style** | toy-inspired pixel art |
| **atlas** | 8 × 11 cells of 192×208 — `1536×2288`, `spriteVersionNumber: 2` |

## Every animation, and what plays it

| | lane | plays when | frames | sprite height |
|---|---|---|---|---|
| <img src="previews/idle.gif" width="76"> | `idle` | Codex is idle <br><sub>the default resting loop</sub> | 6 | 136px |
| <img src="previews/running-right.gif" width="76"> | `running-right` | **you drag it right** <br><sub>travels right with a walking cadence</sub> | 8 | 133px |
| <img src="previews/running-left.gif" width="76"> | `running-left` | **you drag it left** <br><sub>the mirror of running-right</sub> | 8 | 133px |
| <img src="previews/waving.gif" width="76"> | `waving` | greeting <br><sub>a friendly wave</sub> | 4 | 136px |
| <img src="previews/jumping.gif" width="76"> | `jumping` | **you hover it** <br><sub>a small joyful hop — the most-seen animation</sub> | 5 | 134px |
| <img src="previews/failed.gif" width="76"> | `failed` | Codex failed or was cancelled <br><sub>deflated, disappointed</sub> | 8 | 130px |
| <img src="previews/waiting.gif" width="76"> | `waiting` | Codex is blocked on you <br><sub>an expectant, asking pose</sub> | 6 | 136px |
| <img src="previews/running.gif" width="76"> | `running` | Codex is working / thinking <br><sub>tapping a forecast gauge</sub> | 6 | 135px |
| <img src="previews/review.gif" width="76"> | `review` | Codex is reviewing output <br><sub>leaning in, inspecting</sub> | 6 | 136px |

Rows 9 and 10 are the **16 look directions**: as you move your cursor, the pet's head turns to follow it, in 22.5° steps.

The six work poses share the same baseline as the previous loop. [Watch the forecast loop](previews/running.gif).

## All 11 rows

<p align="center">
  <img src="contact-sheet.png" width="640" alt="contact sheet">
</p>

## Artwork and checks

The work poses were drawn with built-in ImageGen, using the current idle sprite as the identity reference. The prompt kept Nimbus’s curl and colors, moved a small puff of cloud to tap the gauge, and gave each reading a distinct reaction. The [v2 validation report](validation.json) covers the delivered atlas.

## Install

```bash
./install.sh --pet nimbus
```

Then **Codex Settings → Appearance / Pets**, and `/pet` to wake it.

