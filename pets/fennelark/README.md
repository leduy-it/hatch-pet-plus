# Fennelark

![Fennelark stands, scampers, waves, hops and sorts a seed](demo.gif)

Watch the edges of the Saltwind flats after rain. A Fennelark darts over the dry crust on two broad
teal feet and carries a seed back to the shelter of a Siltpuff burrow. Its three green crest
feathers rise when it notices you. A small wing lift is its hello.

The atlas has a short alternating gait, a five-frame hop with tucked feet, and a seed-sorting pose
for active work. The upward and downward gaze keys tip its beak with its head. See the
[whole atlas contact sheet](contact-sheet.png) and the [field guide](../../docs/FIELD-GUIDE.md).

Install the pack with `./install.sh --pet fennelark` from the repository root.

## Rebuild the atlas

The [saved key poses](pose-keys.webp) were created with built-in OpenAI image generation from an
original character brief. The prompt called for an ivory and ochre salt-marsh bird with apricot
cheeks, three fennel-green crest feathers and dark teal feet. It specified ten poses, from the
alternating walking keys to a wave, hop, seed handling and upward and downward looks. The existing
Saltorch pose sheet supplied the pixel-art finish reference.

With Pillow installed, run `python3 scripts/assemble-fennelark.py` from the repository root.
