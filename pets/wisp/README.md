# Wisp

> Wisp — a small brass lantern spirit: a glass lantern body holding a blue flame core, two round eyes on the glass, and a purple cloth hood with pointed cat-like ears drawn over the top.

<p align="center">
  <img src="hero.gif" width="240" alt="Wisp idling">
</p>

| | |
|---|---|
| **style** | `3d-toy` |
| **atlas** | 8 × 11 cells of 192×208 — `1536×2288`, `spriteVersionNumber: 2` |
| **chroma key** | `#00FF00` (keyed to transparency, then despilled) |

## Every animation, and what plays it

| | lane | plays when | frames | sprite height |
|---|---|---|---|---|
| <img src="previews/idle.gif" width="76"> | `idle` | Codex is idle <br><sub>the default resting loop</sub> | 6 | 160px |
| <img src="previews/running-right.gif" width="76"> | `running-right` | **you drag it right** <br><sub>travels right with a walking cadence</sub> | 8 | 158px |
| <img src="previews/running-left.gif" width="76"> | `running-left` | **you drag it left** <br><sub>the mirror of running-right</sub> | 8 | 158px |
| <img src="previews/waving.gif" width="76"> | `waving` | greeting <br><sub>a friendly wave</sub> | 4 | 160px |
| <img src="previews/jumping.gif" width="76"> | `jumping` | **you hover it** <br><sub>the whole lantern lifts, the hood tips follow, and the brass foot returns to the idle height</sub> | 5 | 155–164px |
| <img src="previews/failed.gif" width="76"> | `failed` | Codex failed or was cancelled <br><sub>deflated, disappointed</sub> | 8 | 159px |
| <img src="previews/waiting.gif" width="76"> | `waiting` | Codex is blocked on you <br><sub>an expectant, asking pose</sub> | 6 | 159px |
| <img src="previews/running.gif" width="76"> | `running` | Codex is working / thinking <br><sub>focused effort — *not* foot-running</sub> | 6 | 159px |
| <img src="previews/review.gif" width="76"> | `review` | Codex is reviewing output <br><sub>leaning in, inspecting</sub> | 6 | 159px |

Rows 9 and 10 are the **16 look directions**: as you move your cursor, the pet's head turns to follow it, in 22.5° steps.

The jump keeps the idle scale and lifts 36 pixels at its peak. All five poses leave room around the brass ring and foot.

## All 11 rows

<p align="center">
  <img src="contact-sheet.png" width="640" alt="contact sheet">
</p>

## QA

```
wisp PASS key=#00FF00 lean=0.0% ring=10% spread=1%
```

`lean` = pixels still tinted by the chroma key · `ring` = background baked into the sprite · `spread` = how much the pet resizes between lanes. All must be near zero.

## The base art everything was generated from

<p align="center">
  <img src="base.png" width="260" alt="canonical base">
</p>

The repaired jump uses Wisp’s idle sprite as the reference for its brass frame, blue flame, and purple hood.

## Install

```bash
./install.sh --pet wisp
```

Then **Codex Settings → Appearance / Pets**, and `/pet` to wake it.

