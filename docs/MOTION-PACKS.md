# Companion motion extensions

Inko approaches with a walk, slows to a stop, and can settle down with a small
breathing loop. These travels and transitions live in an optional clip pack
beside the original Codex atlas. Codex still reads its v2 atlas and manifest.

## Runtime

Run the setup from the repository root. It creates an isolated
`.motion-venv` with Pillow 11.1.0 and checks WebP support. Use this interpreter
for packing, extraction, and contact sheets.

```bash
python="$(bash scripts/bootstrap-motion-runtime.sh)"
"$python" scripts/validate-motion-pack.py pets/inko/motion/manifest.json
```

## Layout

The motion manifest lives at `pets/<id>/motion/manifest.json`.

```json
{
  "version": 1,
  "petId": "inko",
  "cell": { "width": 192, "height": 208 },
  "clips": {
    "walk-se": {
      "file": "walk-se.webp",
      "frames": 8,
      "frameMs": 120,
      "loop": true,
      "direction": "se"
    }
  }
}
```

Each clip is a horizontal row of RGBA cells. Its dimensions must equal
`cell.width * frames` by `cell.height`. Every frame must contain visible artwork
and transparent margin on every edge. Paths are relative, local basenames only.

A clip's direction describes body travel. The eight directions run clockwise
from `n` through `nw`. The renderer uses idle from the original atlas when a
clip is missing. The shipped start and stop clips use four frames at 100 ms.
Walk loops use eight frames at 120 ms. Other clips cover rest, sleep, carry, and
celebrate.

## Acceptance

1. Attach an approved character reference to every generation job.
2. Generate one coherent strip per job with native alpha.
3. Preserve identity, scale, ground baseline and genuine gait across frames.
4. Extract and pack deterministically; do not redraw or tile a repeated pose.
5. Validate geometry and alpha with `scripts/validate-motion-pack.py`.
6. Independently inspect the contact sheet and animated preview for direction,
   identity drift, clipping and loop continuity before publishing the manifest.
7. Record generation prompt, selected source, QA verdict and source commit.

Drafts live in ignored `.motion-runs/`; unapproved art is not a published clip.
Portfolio consumers pin the source commit and SHA-256 of each delivered file.

## Delivered clips (September 2026)

Each pack supplies eight travel directions, one front-facing start/stop pair,
rest, sleep, carry and celebration. Turning samples actual directional poses along
the shortest arc. Start/stop are front-facing transitions; they are not eight
separately generated transition pairs. Inko's stop reverses its independently
approved gentle four-frame start. East/west and celebration are extracted from
existing approved atlas rows without changing frame content.

Generation prompts used original identity and neutral references, one strip per
job, constant scale/ground, native alpha and no background or symbols. New walking
rows requested eight grounded alternating steps in the named body direction;
rest/sleep requested seated/curled gentle breathing; carry requested a wood parcel
held in both paws. The [review log](qa/) records acceptance and rejected iterations. See the
[Bunny clip manifest](../pets/bunny/motion/manifest.json) and
[Inko clip manifest](../pets/inko/motion/manifest.json) for the published files.
