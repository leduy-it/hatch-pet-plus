# Evolution

A young Mistrill darts around marsh pools. Its evolved form, Rainwarden, takes on the posture of a patient marsh guardian. The line feels continuous when you can recognise the original creature at both ends of the transformation.

![Volt evolves into Anodane](../pets/volt/evolution.gif)

## Try an evolution

Open [Volt in the web gallery](https://duyle.me/pets#companion=volt) and select Anodane in the form picker. You can compare either form's idle, work, and jump animations without leveling up.

From the repository root, install the same pack locally.

```bash
./install.sh --pet volt
```

The installer uses Python 3 to write a plain Codex manifest with the first form at `spritesheet.webp`. In Codex, select Volt under Appearance → Pets. An existing [evolvepet](https://github.com/leduy-it/evolvepet) installation also gets the full pack in `~/.agentpet/pets/volt/`. Evolvepet tracks levels while you work and uses the form unlocked at the current level. The [field guide](FIELD-GUIDE.md) lists complete evolution lines and the [design specs](../specs/) include concepts still awaiting sprites.

## How a pack represents forms

Each form is a complete v2 atlas. Every sheet has nine animation rows and sixteen look directions in an 8×11 grid of 192×208 cells. The [atlas contract](../plugins/hatch-pet-plus/skills/hatch-pet/references/codex-pet-contract.md) covers the dimensions, alpha, and pose order.

```json
{
  "id": "volt",
  "displayName": "Volt",
  "description": "A striped ball of restless energy that grows into a steady guardian.",
  "spriteVersionNumber": 2,
  "spritesheetPath": "stage-1.webp",
  "stages": [
    { "minLevel": 0, "name": "Volt", "spritesheetPath": "stage-1.webp" },
    { "minLevel": 10, "name": "Anodane", "spritesheetPath": "stage-2.webp" }
  ]
}
```

- Keep one stable pet ID and put the stages in ascending `minLevel` order, starting at `0`.
- Point the manifest's top-level `spritesheetPath` at the first form.
- Give each stage its own name and atlas path. Optional `attributes` such as `type`, `hp`, `atk`, `def`, and `spd` describe a form for hosts that use them.
- A host with levels picks the last stage whose `minLevel` is at or below the current level. A manifest without `stages` supplies one form.
- Use numbered stage files for new lines. Existing packs such as Wisp can keep their first form at `spritesheet.webp` and add `stage-2.webp` without renaming the first atlas.

## Design the relationship between forms

Start with the habitat and a behavior you can show in motion. Reefgleam keeps its clicking claws when it becomes Breakerglass. The evolved shape reads through its heavier shell and stance. Record two or three identity anchors in the spec, then decide which silhouette, material, or posture changes as the pet grows.

Preview the two idle frames together at actual pet size, then watch the jump and active-work loops for each form. Look for cropped fins, tails, or props at the highest point of the jump and check that the creature returns to the same ground line on landing. Distinguish the active-work row from the left and right movement rows.

You can also compose a line from existing atlases. The [Grove line](../pets/grove-evo/) pairs Pip and Mossback, with its sources and level thresholds recorded in the [line spec](../specs/lines/grove-evo.json).

## Package two forms

1. Create or select two finished pet atlases using the [hatch-pet workflow](../plugins/hatch-pet-plus/skills/hatch-pet/SKILL.md). Put each one in its own working folder as `spritesheet.webp`.
2. Make a JSON build spec with `id`, optionally `description` and `type`, and `stages`. Each entry has `minLevel`, `name`, and `buildDir` pointing to the folder from the first step. Stage entries can also provide `attributes`.
3. From the repository root, run the following commands. The preview renderer below is for two-stage lines.

```bash
pet_tools=plugins/hatch-pet-plus
validator="$pet_tools/skills/hatch-pet/scripts/validate_atlas.py"
python="$(bash scripts/bootstrap-motion-runtime.sh)"
output=./my-evolving-pet
"$python" "$pet_tools/scripts/merge_stages.py" "$output" ./my-evolution-spec.json
"$python" "$validator" "$output/stage-1.webp" --require-v2
"$python" "$validator" "$output/stage-2.webp" --require-v2
"$python" "$pet_tools/scripts/make_evolution_gif.py" "$output"
```

The merge step writes `pet.json` and the numbered WebP files, and copies contact sheets, validation reports, and previews when present. The GIF dims the backdrop during the form swap so both silhouettes remain visible. View the contact sheets and play the GIF before submitting the pack. The historical end-to-end generation wrappers assume the original developer's local workspace. The commands above build from prepared atlas files in any checkout.

[Contribute a new line](../CONTRIBUTING.md)
