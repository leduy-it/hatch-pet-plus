# Collection key poses

The included WebP sheets contain four ImageGen key poses per character: neutral, right-facing leading step, right-facing passing step, and greeting. The prompts preserved each character's silhouette and distinguishing features, used a transparent background, and requested small deliberate pixel clusters without detached effects. The Sprocket family uses enamel, clay, ivory panels, square armor, felt, and a decal finish so the six companions read differently at pet size.

Run `python3 scripts/assemble-collection-refresh.py assets/collection-keys pets` with Pillow installed to rebuild the individual atlases. The assembler applies shared scale and ground registration and gives each pet its own movement range. Gracies uses separate reference-based animation strips for the jump and six-frame laptop loop. The two Grove stages and three Sprocket stages reuse their corresponding individual atlases.

Blip keeps its blue droplet silhouette and yellow antenna. At level 8 it becomes Beacon, a finned lantern that hovers and uses its yellow lamp to guide others. The first form keeps the original filename so existing installations and links can still resolve it.
