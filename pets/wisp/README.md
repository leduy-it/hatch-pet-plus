# Wisp → Tollwarden

Wisp is a small lantern spirit that follows the edges of the shore. A blue flame burns behind its glass belly, and two bright eyes peek out from under its stitched purple hood.

<p align="center">
  <img src="evolution.gif" width="192" alt="A hovering Wisp evolves into Tollwarden with a brass reflector and bell tassels">
</p>

At level 10, Wisp becomes **Tollwarden**, a harbor guardian. Its crown ring gives way to a brass reflector, its hood opens into a weighted mantle, and each tassel gains a bell. Its glass still holds the same blue flame.

| Form | Unlock | Atlas | Motion |
| --- | ---: | --- | --- |
| Wisp | 0 | [Spritesheet](spritesheet.webp) · [Contact sheet](contact-sheet.png) | [Jump](previews/jumping.gif) |
| Tollwarden | 10 | [Spritesheet](stage-2.webp) · [Contact sheet](contact-sheet-2.png) | [Glide](previews/stage-2/running-right.gif) · [Jump](previews/stage-2/jumping.gif) |

Codex uses Wisp as the default form. Evolvepet uses both forms and applies the level threshold. [Meet Wisp in the web field guide](https://duyle.me/pets#companion=wisp).

## Wisp's animations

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

Each form has nine animation lanes and sixteen look directions. Wisp's jump rises 36 pixels at its peak and leaves room around the brass ring and footing in every frame.

Tollwarden glides with its cape trailing, greets with one lift of a bell, and flares its mantle at the top of a jump. As it looks around, the faceplate and hood turn while the lantern stays hovering at the same height.

Both 1536 × 2288 WebP atlases use version 2. The original Wisp atlas is the first form. The [Tollwarden art notes](art/README.md) describe how to rebuild the second form.

## Install

```bash
./install.sh --pet wisp
```

Then **Codex Settings → Appearance / Pets**, and `/pet` to wake it.

