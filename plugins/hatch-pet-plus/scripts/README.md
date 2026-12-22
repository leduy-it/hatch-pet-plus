# Atlas tools

These scripts support the build, repair, and preview of the pet packs. The [contribution guide](../../../CONTRIBUTING.md) shows the current validation command. The [build notes](../../../docs/LESSONS.md) describe the defects that motivated the additional checks.

| Task | Script |
| --- | --- |
| Check geometry, alpha, chroma, and scale for a single-form pack with Pillow and NumPy installed | [verify_pet.py](verify_pet.py) |
| Merge two or more prepared forms into a pack | [merge_stages.py](merge_stages.py) |
| Render a two-form transition | [make_evolution_gif.py](make_evolution_gif.py) |
| Choose or normalize the key on older chroma-key sources | [pick_key.py](pick_key.py), [normalize_bg.py](normalize_bg.py) |
| Clean edge color on older sources or atlases | [despill_strips.py](despill_strips.py), [despill_atlas.py](despill_atlas.py) |
| Repair slot extraction, lane scale, or look-pose centering | [extract_slots.py](extract_slots.py), [normalize_lane_scale.py](normalize_lane_scale.py), [pad_look_row.py](pad_look_row.py) |

The legacy `e2e_*.sh`, `evolve_all.sh`, and `assemble_evolution_line.py` depend on paths from the original development setup. To package prepared sheets from a fresh checkout, follow the [evolution guide](../../../docs/EVOLUTION.md#package-two-forms).
