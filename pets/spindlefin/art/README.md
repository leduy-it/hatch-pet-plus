# Spindlefin and Loomwake source art

The motion and gaze boards were drawn with built-in ImageGen. The early form was prompted as a
slender jade-and-indigo river-dragon with amber eyes, a pale angular muzzle, ivory gill streamers,
copper cheek bars and a long forked tail. Its neutral pose grounded the evolved form, which added
a swept crown and a broad, ribbed sail along the spine to suggest the animal's role diverting silt.
Both prompts asked for an original hand-painted creature-game silhouette on transparent alpha.

Each form has a ten-pose motion board and an eight-pose gaze board. Motion keys cover idle, two
glides, greeting, jump, failure, waiting, working, and vertical cursor-facing pitches. The gaze
board was prompted with a top-to-bottom clockwise sweep from looking up to near-down. The
assembler uses the motion sheet's down-facing cardinal and mirrors the approved side gazes to
finish the opposite arc.

- Spindlefin [motion](spindlefin-poses.webp) and [gaze](spindlefin-look.webp)
- Loomwake [motion](loomwake-poses.webp) and [gaze](loomwake-look.webp)

Run from the repository root with Python and Pillow installed.

```bash
python3 scripts/assemble-spindlefin.py pets/spindlefin/art pets
```

Both sources use native alpha. The atlas validator checks the encoded WebPs. The secondary
verify-pet check also scans for duplicate lanes, baked backgrounds and cross-lane size changes.
For this jade palette, the secondary check uses an unused magenta key as its color-spill test.
