# Codex pet collection

Each pet has a full 8×11 v2 atlas with nine animation lanes and 16 cursor-facing frames.

## Wildlife

![Wildlife animation preview](../assets/wildlife-keys/wildlife-preview.gif)

| Pet | Habitat and motion | Evolution |
| --- | --- | --- |
| [Mistrill](mistrill/pet.json) | Marsh pools. Teardrop gills and a quick hop. | Rainwarden at level 8 |
| [Bramblekin](bramblekin/pet.json) | Forest floor. Fern plates and a deliberate gait. | Canopyback at level 10 |
| [Cinderfin](cinderfin/pet.json) | Volcanic slopes. A coral fin and a low, fast scamper. | Furnacefin at level 12 |
| [Lumenwing](lumenwing/pet.json) | Woodlands at dusk. Slow hovering and a wing-led greeting. | |
| [Basaltuff](basaltuff/pet.json) | Rocky ledges. A short, steady stride and a small hop. | |
| [Kitewisp](kitewisp/pet.json) | Windy ridges. A long glide and a curling tail. | |
| [Reefgleam](reefgleam/pet.json) | Tidal pools. Frosted sea-glass plates, clicking claws and a low gait. | Breakerglass at level 9 |
| [Siltpuff](siltpuff/pet.json) | Desert dunes. A striped hood and broad digging paws. | Dunekeeper at level 11 |
| [Aurorail](aurorail/pet.json) | Ridgelines. A feather tuft, ribbon tail and a fluttering hop. | |
| [Saltorch](saltorch/pet.json) | Salt pans. Rounded salt crystals and short, apricot-colored legs. | |
| [Glasswake](glasswake/pet.json) | Sheltered coastal water. A scalloped bell pulses over short curled arms. | |
| [Knotling](knotling/pet.json) | Fallen branches. Six quick feet and a thread-wrapped body. | |

Source sheets and build instructions are available for [the first wildlife release](../assets/wildlife-keys/), [Shore and Dunes](../assets/shore-and-dunes-keys/), and [Glasswake and Knotling](../assets/tidepool-and-woodland-keys/).

## More companions

| | pet | style | |
|---|---|---|---|
| <img src="blip/hero.gif" width="64"> | **[Blip](blip/)** | `flat-vector` |  |
| <img src="bunny/hero.gif" width="64"> | **[Bunny](bunny/)** | `pixel` |  |
| <img src="inko/hero.gif" width="64"> | **[Inko](inko/)** | `painterly` |  |
| <img src="kiln/hero.gif" width="64"> | **[Kiln](kiln/)** | `clay` |  |
| <img src="mossback/hero.gif" width="64"> | **[Mossback](mossback/)** | `plush` |  |
| <img src="nimbus/hero.gif" width="64"> | **[Nimbus](nimbus/)** | `3d-toy` |  |
| <img src="pip/hero.gif" width="64"> | **[Pip](pip/)** | `sticker` |  |
| <img src="volt/hero.gif" width="64"> | **[Volt](volt/)** | `3d-toy` | **evolves** — Volt → Anodane |

---

## Evolution lines — built from existing pets, zero new art

<p align="center">
  <img src="../examples/showcase-evolution.gif" width="620" alt="evolving pets">
</p>

A full atlas can serve as an evolution stage. These pets chain existing atlases as they level
up. Define your own line in a JSON file and run:
`scripts/assemble_evolution_line.py <line.json>`.

| | line | evolves |
|---|---|---|
| <img src="grove-evo/hero.gif" width="64"> | **[Pip](grove-evo/)** | Pip (Lv 0) → Mossback (Lv 12) |
| <img src="sprocket-evo/hero.gif" width="64"> | **[Sprocket](sprocket-evo/)** | Sprocket 8-bit (Lv 0) → Sprocket Vector (Lv 8) → Sprocket HD (Lv 20) |

<details>
<summary>Archived standalone Sprocket packs</summary>

[Toy](bot-3d-toy/) · [Clay](bot-clay/) · [Vector](bot-flat-vector/) · [Pixel](bot-pixel/) · [Plush](bot-plush/) · [Sticker](bot-sticker/)

Install an archived variant by its original ID, for example `./install.sh --pet bot-plush`.

</details>

---

## Install

```bash
./install.sh --pet <name>     # one
./install.sh --pet            # current collection
```

An evolving pet installs its first form into Codex (which cannot level pets up) and, if you have
[evolvepet](https://github.com/leduy-it/evolvepet), every stage into it. Format and build guide:
**[../docs/EVOLUTION.md](../docs/EVOLUTION.md)**.

