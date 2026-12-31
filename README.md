# Hatch Pet Plus

Original animated companions for Codex and a toolkit for making your own. Hatch Pet Plus began with Bunny, a pixel companion built from three reference images. Now you can share your desktop with a marsh amphibian, a tide-pool jelly, or a lantern spirit, each with its own way of resting, moving, and reacting to your cursor.

[See the Pocket World on duyle.me](https://duyle.me/pets) · [Browse installable pets](pets/README.md) · [Read the docs](docs/README.md)

![Wildlife companions demonstrating their animation loops](assets/wildlife-keys/wildlife-preview.gif)

## Meet the companions

Mistrill tucks its tail and hops at the edge of a marsh. Reefgleam scuttles low under frosted sea-glass plates. Knotling scurries over fallen branches on six feet. Glasswake drifts through tide pools with a pulsing bell. Flora, shells, and terrain give the wildlife different silhouettes, colors, and ways to move. [Wildlife field guide](docs/FIELD-GUIDE.md)

The collection also includes elemental characters like Cobble and Wisp, plus companions in styles from Bunny’s pixel art to Inko’s painted ink. Hover over Cobble and its mossy head dips into a short, heavy hop. Wisp lifts its whole lantern and settles back onto its brass foot. The original Sprocket variants are available in the catalog archive. [Full pet catalog](pets/README.md)

| [Cobble](pets/cobble/README.md) | [Wisp](pets/wisp/README.md) |
| --- | --- |
| <img src="pets/cobble/previews/jumping.gif" width="128" alt="Cobble crouching, hopping, and landing with its moss cap in frame"> | <img src="pets/wisp/previews/jumping.gif" width="128" alt="Wisp lifting its lantern and settling back down"> |

## Install a pet

Run these commands in Bash. The installer uses Python 3 when preparing the first form of an evolving pack.

```bash
git clone https://github.com/leduy-it/hatch-pet-plus.git
cd hatch-pet-plus
./install.sh --list
./install.sh --pet mistrill
```

Use `./install.sh --pet` to install the current collection, or pass a catalog ID after `--pet` to pick a different companion.

In the desktop app, open **Settings → Pets** (under **Appearance** in some versions), refresh custom pets, and select Mistrill. Enter `/pet` to show it. [OpenAI’s desktop pet guide](https://learn.chatgpt.com/docs/pets)

## See a pet evolve

[Galequill](pets/galequill/) braces into the ridge wind. Mossback gets a stronger takeoff and
softer landing, and Nimbus checks the weather on a pocket gauge.

[Spindlefin](pets/spindlefin/) is a young river dragon whose ivory gill ribbons trail beneath flooded
roots. At level 11 it becomes Loomwake, with an extended crest, sail fins and a pleated keel that
shields smaller swimmers from the current. [See the evolution](pets/spindlefin/evolution.gif)

The previous release brought [Fennelark](pets/fennelark/) to Saltwind and added a second form for Wisp.
Fennelark carries seeds to sheltered burrows. Wisp becomes [Tollwarden](pets/wisp/) at level 10,
with a brass reflector that carries its blue light through the harbor fog. [Preview Tollwarden](https://duyle.me/pets#companion=wisp&form=2)

<img src="pets/wisp/evolution.gif" width="420" alt="Wisp transforms into Tollwarden, keeping its blue flame and gaining a broad reflector and bell tassels">

Mistrill becomes Rainwarden at level 8, and Reefgleam hardens into Breakerglass at level 9. Each released form has a complete atlas of its own, so it can hop, turn to follow the pointer, and react to work just like its first form. Single-form pets such as Glasswake have the same full set of animations.

Codex displays the first form. With EvolvePet and its local library set up, the installer also copies the complete evolution line into `~/.agentpet/pets/`. EvolvePet unlocks each form at the level listed in the pack. See which species have playable evolutions and how to build a line of your own. [Evolution guide](docs/EVOLUTION.md) · [EvolvePet](https://github.com/leduy-it/evolvepet)

## Hatch your own companion

Use Hatch Pet Plus to turn a short concept or your own character art into a complete Codex pack. The plugin supports pixel, plush, clay, vinyl sticker, flat vector, 3D toy, painterly, and brand-inspired styles. Start with a character the animation can keep recognizable in every pose.

### Codex

From the cloned repository, run `./install.sh --codex`. It registers the local plugin in your personal marketplace when `jq` is available. Enable **Hatch Pet Plus** in Codex, then describe a pet or attach reference art.

<details>
<summary>Register the plugin manually</summary>

If the installer cannot find `jq`, add this entry to the `plugins` array in `~/.agents/plugins/marketplace.json`. Set the path to the absolute plugin destination printed by the installer.

```json
{
  "name": "hatch-pet-plus",
  "source": {
    "source": "local",
    "path": "/absolute/path/to/.codex/plugins/hatch-pet-plus"
  },
  "policy": { "installation": "AVAILABLE" },
  "category": "Creative"
}
```

</details>

### Claude Code

Run these commands in a terminal. `--sparse` downloads only the plugin, about 11 MB; without it, Claude Code also downloads the pet artwork, about 360 MB. The plugin uses a working Codex CLI for its image generation workflow.

```bash
claude plugin marketplace add leduy-it/hatch-pet-plus --sparse .claude-plugin plugins
claude plugin install hatch-pet-plus@leduy-pets
```

Then describe a pet inside Claude Code.

```text
/hatch-pet a pot-bellied terracotta jar-creature with a lid for a hat, claymation style
```

See how Bunny’s reference art became working animation lanes, with a contact sheet and validation results. [Bunny’s build](pets/bunny/README.md)

## Build and contribute

A Codex v2 pack uses a **1536 × 2288** spritesheet with an **8 × 11** grid of **192 × 208** cells. Nine rows hold the animation lanes. Hovering plays `jumping`, dragging uses the two directional run lanes, and Codex’s working state uses `running`. The last two rows hold 16 cursor-facing poses. Each evolution stage uses the same format. [Pipeline and validation scripts](plugins/hatch-pet-plus/scripts/README.md) · [Build lessons](docs/LESSONS.md)

Inko and Bunny also have separate packs for eight travel directions and actions such as sleeping, carrying, and celebrating. The portfolio consumes these motion clips alongside the Codex atlases. [Motion pack format and QA](docs/MOTION-PACKS.md)

Contribute a new character, an animation fix, or a documentation improvement. Include the intended behavior and a preview when proposing a sprite change. [Contribution guide](CONTRIBUTING.md) · [Issue tracker](https://github.com/leduy-it/hatch-pet-plus/issues)

## Artwork and licensing

The asset notice lists the mascot artwork dedicated under CC0. The plugin wrapper, installer, and documentation are MIT-licensed. The bundled OpenAI `hatch-pet` skill has its own license. [Mascot assets](assets/README.md) · [CC0 asset notice](assets/LICENSE) · [MIT terms](LICENSES/MIT.txt) · [Upstream hatch-pet skill](https://github.com/openai/skills/tree/main/skills/.curated/hatch-pet) · [Bundled skill license](plugins/hatch-pet-plus/skills/hatch-pet/LICENSE.txt)
