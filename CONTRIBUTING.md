# Contributing to Hatch Pet Plus

Start with a pet you would enjoy sharing your desk with. Its first useful detail can be small. A lantern that leans forward before a hop, a crab that walks low, or a work pose with a prop it holds the way you would expect.

## Pick something to work on

- **Improve an existing pet.** Reproduce the issue in the [web gallery](https://duyle.me/pets) or the desktop host and note the pet ID, form, animation, and affected frame. A short recording works well for a flicker or a clipped jump.
- **Propose a creature.** Give it a habitat, a distinctive silhouette, and one behavior you would recognise in motion. A sketch or a short description is enough to start the discussion. Use original designs or references you have permission to contribute.
- **Build an evolution.** Read the [evolution guide](docs/EVOLUTION.md). Include the features that survive the change and what the evolved form does differently.
- **Improve a guide or tool.** Follow the relevant commands from a fresh checkout and include the result in the pull request.

## Check the files people will use

A new pet belongs under `pets/<id>/` with a stable lowercase ID, a `pet.json` manifest, and the WebP atlas it points to. Use the [v2 atlas contract](plugins/hatch-pet-plus/skills/hatch-pet/references/codex-pet-contract.md) for geometry and [motion-pack guide](docs/MOTION-PACKS.md) for optional travel and rest clips.

Run the structural check from the repository root for each atlas you changed. For a multi-form pack, use the file listed for each stage.

```bash
python="$(bash scripts/bootstrap-motion-runtime.sh)"
"$python" plugins/hatch-pet-plus/skills/hatch-pet/scripts/validate_atlas.py \
  pets/wisp/spritesheet.webp --require-v2
```

Watch affected animations at pet size on a light and a dark background. For jumps, check the complete takeoff, apex, and landing. When repairing one row, compare the other rows against the original atlas. Include a compact preview and describe what you visually checked. [The QA rubric](plugins/hatch-pet-plus/skills/hatch-pet/references/qa-rubric.md) covers details a successful geometry check can miss.

To submit a new species, add its collection entry and link the preview and source or design notes. A note on source references, any generated art, and how you handled transparency helps others reproduce or maintain it.

## Open a focused pull request

Explain what changed, how someone can try it, and which checks you ran. Keep artwork and specifications together when they describe a single pet or evolution. For a bug report, include your host version and the smallest steps that show the issue.

Open an [issue](https://github.com/leduy-it/hatch-pet-plus/issues) for an idea or bug, or send a [pull request](https://github.com/leduy-it/hatch-pet-plus/pulls) for a tested change. See the [CC0 notice](assets/LICENSE) for the listed artwork, the [MIT terms](LICENSES/MIT.txt) for the plugin wrapper, installer, and documentation, and the [license bundled with the skill](plugins/hatch-pet-plus/skills/hatch-pet/LICENSE.txt). Identify any third-party material you propose and include the applicable license or permission.
