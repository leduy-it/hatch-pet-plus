# Pet packs

Browse the [field guide](../docs/FIELD-GUIDE.md) to meet the creatures by habitat and compare their forms. [The web gallery](https://duyle.me/pets) lets you play an animation or preview an evolution before installing.

## Install a pet

Run these commands from the repository root.

```bash
./install.sh --list
./install.sh --pet bunny
```

The pack ID for Gracies is `bunny`. Choose the pet in Codex under Appearance → Pets. Run `./install.sh --pet` to install the active collection. An evolving pack shows its first form in Codex. [The evolution guide](../docs/EVOLUTION.md) explains how to use the other forms in the gallery or evolvepet.

## Find a pack by name

| Group | Packs |
| --- | --- |
| Desk companions | [Gracies](bunny/), [Inko](inko/), [Blip](blip/), [Kiln](kiln/), [Nimbus](nimbus/), [Pip](pip/), [Mossback](mossback/) |
| Elemental companions | [Volt](volt/), [Firetail](firetail/), [Dewel](dewel/), [Sprig](sprig/), [Cobble](cobble/), [Wisp → Tollwarden](wisp/) |
| Woodland and marsh | [Bramblekin](bramblekin/), [Knotling](knotling/), [Lumenwing](lumenwing/), [Mistrill](mistrill/), [Spindlefin → Loomwake](spindlefin/), [Grove line](grove-evo/) |
| Coast and dunes | [Fennelark](fennelark/), [Glasswake](glasswake/), [Reefgleam](reefgleam/), [Saltorch](saltorch/), [Siltpuff](siltpuff/) |
| Ridges and volcanic slopes | [Aurorail](aurorail/), [Basaltuff](basaltuff/), [Cinderfin](cinderfin/), [Galequill](galequill/), [Kitewisp](kitewisp/) |

The folders hold each pet's manifest and v2 atlas. Some packs also include an animation demo, contact sheets, or source details. See the [art index](../assets/) for the wildlife source sheets and rebuild commands.

<details>
<summary>Sprocket archive</summary>

[Sprocket's evolution line](sprocket-evo/) remains part of the collection. You can still install a standalone variant by ID, for example `./install.sh --pet bot-plush`.

[Toy](bot-3d-toy/) · [Clay](bot-clay/) · [Vector](bot-flat-vector/) · [Pixel](bot-pixel/) · [Plush](bot-plush/) · [Sticker](bot-sticker/)

</details>
