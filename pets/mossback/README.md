# Mossback

> Mossback — a small round cozy creature like a living cushion of forest floor, PLUSH/FELT style. Its body is a soft dome of deep-green moss with a stitched felt underside in warm oatmeal. Two tiny amber eyes peek out from under the mossy fringe. Three small coral-pink mushroom caps grow on its back. Four stubby felt feet. Visible fabric weave and stitched seams, matte fibre texture.

<p align="center">
  <img src="hero.gif" width="240" alt="Mossback idling">
</p>

| | |
|---|---|
| **style** | `plush` |
| **atlas** | 8 × 11 cells of 192×208 — `1536×2288`, `spriteVersionNumber: 2` |
| **chroma key** | `#00FFFF` (keyed to transparency, then despilled) |

## Every animation, and what plays it

| | lane | plays when | frames | sprite height |
|---|---|---|---|---|
| <img src="previews/idle.gif" width="76"> | `idle` | Codex is idle <br><sub>the default resting loop</sub> | 6 | 158px |
| <img src="previews/running-right.gif" width="76"> | `running-right` | **you drag it right** <br><sub>travels right with a walking cadence</sub> | 8 | 157px |
| <img src="previews/running-left.gif" width="76"> | `running-left` | **you drag it left** <br><sub>the mirror of running-right</sub> | 8 | 159px |
| <img src="previews/waving.gif" width="76"> | `waving` | greeting <br><sub>a friendly wave</sub> | 4 | 160px |
| <img src="previews/jumping.gif" width="76"> | `jumping` | **you hover it** <br><sub>a small joyful hop — the most-seen animation</sub> | 5 | 132px |
| <img src="previews/failed.gif" width="76"> | `failed` | Codex failed or was cancelled <br><sub>deflated, disappointed</sub> | 8 | 158px |
| <img src="previews/waiting.gif" width="76"> | `waiting` | Codex is blocked on you <br><sub>an expectant, asking pose</sub> | 6 | 158px |
| <img src="previews/running.gif" width="76"> | `running` | Codex is working / thinking <br><sub>focused effort — *not* foot-running</sub> | 6 | 160px |
| <img src="previews/review.gif" width="76"> | `review` | Codex is reviewing output <br><sub>leaning in, inspecting</sub> | 6 | 158px |

Rows 9 and 10 are the **16 look directions**: as you move your cursor, the pet's head turns to follow it, in 22.5° steps.

The hop compresses and stretches Mossback within the same cell. Its forepaws lift as it pushes off,
tuck at the apex, and reach down before the landing. Its feet rise 36 px and return to their original baseline.
The three mushroom caps, moss fringe, and amber eyes carry through all five poses.

[Jump pose artwork](jump-poses.webp) · [Atlas validation](validation.json)

## All 11 rows

<p align="center">
  <img src="contact-sheet.png" width="640" alt="contact sheet">
</p>

## Source and verification

The five jump poses were redrawn with built-in OpenAI image generation using the current idle
sprite and old jump strip as references. The brief called for a low crouch, a full spring with
rising forepaws, tucked paws at the apex, feet reaching down, and a compressed landing. It kept the
three coral caps and amber eyes on the same moss-covered plush body. The other decoded atlas cells
were preserved exactly. The Grove line uses the same Mossback atlas.

The [original character art](base.png) and [new jump reference](jump-poses.webp) are included.

## Install

```bash
./install.sh --pet mossback
```

Then **Codex Settings → Appearance / Pets**, and `/pet` to wake it.

