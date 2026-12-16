# Wildlife sprite sources

The six original wildlife species and three evolved forms use hand-placed pixel-style clusters generated with built-in ImageGen. Each source sheet has five columns and two rows. The poses in order are idle, rightward reach, rightward passing step, greeting, airborne, disappointed, attentive, working, looking up, and looking down.

Each one-character prompt uses the appearance cues in [the wildlife catalog](../../pets/README.md) and asks for a consistent palette, readable anatomy, separated silhouettes, and transparent gutters. Rainwarden and Canopyback use the corresponding starter sheets as visual references. Furnacefin uses the same basalt, peach, and coral identity shared by Cinderfin.

Rebuild the wildlife atlases with Pillow installed.

```bash
python3 scripts/assemble-collection-refresh.py assets/wildlife-keys pets --wildlife
```

The assembler keeps a common pixel scale within each form, anchors each cell consistently, and uses separate motion ranges for limb travel, hovering, and hops. The nine states use distinct source poses when their silhouettes change. The cursor-facing game poses use the authored up, down, and right views with small frame shifts and mirrored left poses.
