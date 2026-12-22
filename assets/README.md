# Source artwork

Bunny began with three reference renders. Later mascots started with a silhouette or a single behavior. These folders preserve artwork and the source sheets used to build the animated collection.

| Collection | What you can find |
| --- | --- |
| [Bunny references](../examples/) | Reference renders, canonical sprite, and the original build previews |
| [Mascot bases](mascots/) and [mascot studies](mascots-plus/) | Individual character art and transparent cutouts where available |
| [Original collection keys](collection-keys/) | Neutral, travel, and greeting poses for the desk companions |
| [Wildlife source sheets](wildlife-keys/) | Marsh, woodland, and ridge species, including the Rainwarden, Canopyback, and Furnacefin forms |
| [Shore and Dunes](shore-and-dunes-keys/) | Walking and expression sheets for coastal and desert species |
| [Glasswake and Knotling](tidepool-and-woodland-keys/) | Key poses for the pulsing tidepool bell and six-footed thread weaver |
| [Elemental studies](../examples/elemental/) and [design specs](../specs/) | Base art and evolution concepts, including forms still in design |

The [asset notice](LICENSE) lists the mascot artwork covered by CC0. Check the terms for the specific material you want to reuse. The [bundled skill license](../plugins/hatch-pet-plus/skills/hatch-pet/LICENSE.txt) covers the skill.

## Build from a reference

Use `base.png` as the identity reference for a hatch-pet build. A transparent `cutout.png` works as a standalone illustration. For a ready-to-install animation atlas, see the [pet packs](../pets/).

```text
/hatch-pet use assets/mascots/mossback/base.png as the reference for a new pet
```

The wildlife source folders include their rebuild commands. Work against a separate output folder when comparing generated atlases. Some shipped files also have hand-reviewed animation repairs.

## How hard is each style to cut out?

During the original chroma-key tests, flat-vector bases had 9.1% visible green contamination on sampled silhouette edges. Painterly bases reached 19.2%. The despill pass reduced each sample to 0.0%. The [build notes](../docs/LESSONS.md#3-chroma-keying-fur-thresholds-and-lossy-webp) document the measurement and the lossless WebP export.
