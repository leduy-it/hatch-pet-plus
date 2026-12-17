# Shore and Dunes sprite sources

Built-in ImageGen produced a walking key sheet and a separate expression sheet for Reefgleam, Breakerglass, Siltpuff, Dunekeeper, Aurorail, and Saltorch. The walking sheet shows a neutral pose, two rightward steps, and a greeting. The expression sheet shows a jump, disappointment, attention, work, an upward look, and a downward look.

The prompts use the animal descriptions in the pet manifests, with added pale sea-glass plates for Breakerglass and broad digging toes and chest fur for Dunekeeper. Each asks for clean pixel clusters, intact limbs, transparent gutters, and visually distinct movement keys. The expression prompts use the matching walking sheet as the character reference and request the same anatomy, coloring, and silhouette.

Rebuild both forms of the two evolution lines and the two standalone atlases with Pillow installed.

```sh
python3 scripts/assemble-shore-and-dunes.py assets/shore-and-dunes-keys pets
```
