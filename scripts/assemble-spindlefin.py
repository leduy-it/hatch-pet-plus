#!/usr/bin/env python3
"""Build Spindlefin and Loomwake from motion and gaze sprite sheets."""

from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path
from statistics import median

from PIL import Image


def extract_poses(source, columns, components, group_image):
    with Image.open(source) as sheet:
        image = sheet.convert("RGBA")
    mask = image.copy()
    mask.putalpha(image.getchannel("A").point(lambda opacity: 255 if opacity >= 164 else 0))
    connected = components(mask)
    if not connected:
        raise ValueError(f"{source.name}: no poses")
    cutoff = max(part["area"] for part in connected) * 0.23
    poses = [part for part in connected if part["area"] >= cutoff]
    if len(poses) != 2 * columns:
        raise ValueError(f"{source.name}: found {len(poses)} complete poses, expected {2 * columns}")
    poses.sort(key=lambda part: (part["bbox"][1] >= image.height / 2, part["center_x"]))
    return [group_image(image, [part], padding=0) for part in poses]


def stabilize_height(sprites, reference_height):
    # The tail changes its silhouette as it swims, but the body stays recognizably the same size.
    floor = round(reference_height * 0.97)
    ceiling = round(reference_height * 1.035)
    return [
        sprite.resize((sprite.width, min(ceiling, max(floor, sprite.height))), Image.Resampling.BICUBIC)
        for sprite in sprites
    ]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Directory with the four approved pose sheets")
    parser.add_argument("pets", type=Path, help="Destination pets directory")
    args = parser.parse_args()

    scripts = Path(__file__).parent
    atlas = run_path(str(scripts / "assemble-collection-refresh.py"))
    extraction = run_path(str(scripts / "assemble-shore-and-dunes.py"))
    frames = run_path(str(scripts.parent / "plugins/hatch-pet-plus/skills/hatch-pet/scripts/extract_strip_frames.py"))
    components = frames["connected_components"]
    group_image = frames["component_group_image"]
    Motion = atlas["Motion"]
    forms = (
        ("spindlefin", Motion(136, 3, 8, 28, hover=14)),
        ("loomwake", Motion(145, 2, 5, 21, hover=11)),
    )
    for stage, (name, motion) in enumerate(forms, 1):
        motion_keys = extract_poses(args.source / f"{name}-poses.webp", 5, components, group_image)
        gaze_keys = extract_poses(args.source / f"{name}-look.webp", 4, components, group_image)
        reference = median(sprite.height for sprite in motion_keys)
        motion_keys = stabilize_height(motion_keys, reference)
        lanes = atlas["draw_wildlife_lanes"](motion_keys, motion)

        # Register each gaze against the same motion scale and baseline. The down-facing
        # cardinal is drawn in the motion sheet. Mirroring the other angles completes the arc.
        motion_scale = atlas["register_wildlife_keys"](motion_keys, motion)[0].height / motion_keys[0].height
        gaze_keys = stabilize_height(extraction["match_scale"](motion_keys, gaze_keys), reference)
        gaze_keys.append(motion_keys[-1])
        gaze_scale = min(motion_scale, 158 / max(key.width for key in gaze_keys))
        scaled_gazes = [
            sprite.resize((round(sprite.width * gaze_scale), round(sprite.height * gaze_scale)),
                          Image.Resampling.BICUBIC)
            for sprite in gaze_keys
        ]
        pose = atlas["pose"]
        lanes[9] = [pose(sprite, motion) for sprite in scaled_gazes[:8]]
        lanes[10] = [
            pose(scaled_gazes[8], motion),
            *[pose(sprite, motion, mirror=True) for sprite in scaled_gazes[7:0:-1]],
        ]
        # Bicubic resampling can leave invisible RGB under a zero alpha channel.
        transparent = Image.new("RGBA", (192, 208))
        lanes = [[Image.alpha_composite(transparent, frame) for frame in lane] for lane in lanes]
        atlas["save_atlas"](f"spindlefin/stage-{stage}", lanes, args.pets)


if __name__ == "__main__":
    main()
