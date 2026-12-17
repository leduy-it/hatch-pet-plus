# Glasswake and Knotling sprite sources

Built-in ImageGen produced both pixel-art character sheets. Glasswake's prompt asks for a wide translucent-looking turquoise bell with a scalloped rim and three connected ribbon fins. Knotling's asks for a terracotta thread weaver with a knotted round abdomen, moss stitches, and six short feet. Each sheet uses a five-column, two-row layout with ten poses. Reading order is idle, rightward reach, passing step, greeting, airborne, disappointed, attentive, working, looking up, and looking down.

Glasswake rises above the baseline and stretches gently as its bell pulses. Knotling stays close to the ground and alternates between reach and contact poses. Both have nine animation rows and sixteen cursor-facing poses.

Rebuild the two atlases with Pillow installed.

```sh
python3 scripts/assemble-glasswake-and-knotling.py assets/tidepool-and-woodland-keys pets
```
