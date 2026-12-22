# Galequill

![Galequill rests, scurries, waves, hops, and braces into a gust](demo.gif)

Galequill is a short-legged stoat that shelters among the basalt spires of Ember Ridge. When a gust
catches it in the open, its padded paws spread and the two slate quill fans on its cheeks sweep
back. Look for the warm freckle marks between its round ears and its short, blunt tail.

The right and left travel loops alternate an outstretched forepaw with a gathered landing. A
five-frame hop tucks the paws at the apex. Its active-work animation crouches into a gust and rises
again with the paws on their original baseline. The cursor-facing poses turn its muzzle up, down,
and to either side.

[Jump](jump.gif) · [Gust brace](gust-brace.gif) · [Atlas contact sheet](contact-sheet.png)

Install from the repository root with `./install.sh --pet galequill`.

## Rebuild

The [ten saved pose keys](pose-keys.webp) were made with built-in ImageGen using the Basaltuff sheet
as a pixel finish and grid reference. The brief described an original wingless stoat with plush
aubergine fur, an oat muzzle and chest, short padded paws, round ears, warm eyes, ochre brow
freckles, a square tail, and paired slate-blue fans of cheek plumage. The two rows contain idle,
two alternating scamper keys, wave, tucked jump, cautious recovery, alert waiting, low gust brace,
look up, and look down on transparency.

Run these commands from the repository root.

```bash
pet_python="$(bash scripts/bootstrap-motion-runtime.sh)"
"$pet_python" scripts/assemble-galequill.py
"$pet_python" plugins/hatch-pet-plus/skills/hatch-pet/scripts/validate_atlas.py \
  pets/galequill/spritesheet.webp --require-v2
"$pet_python" plugins/hatch-pet-plus/skills/hatch-pet/scripts/make_contact_sheet.py \
  pets/galequill/spritesheet.webp --output pets/galequill/contact-sheet.png
```
