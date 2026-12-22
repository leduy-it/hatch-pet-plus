#!/usr/bin/env python3
"""Build Tollwarden from its approved motion poses and rightward gaze arc."""

from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path

from PIL import Image


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Directory with the Tollwarden pose and look sheets")
    parser.add_argument("pets", type=Path, help="Destination pets directory")
    args = parser.parse_args()

    scripts = Path(__file__).parent
    atlas = run_path(str(scripts / "assemble-collection-refresh.py"))
    extraction = run_path(str(scripts / "assemble-shore-and-dunes.py"))
    extract = extraction["extract_sheet"]
    silhouette = atlas["largest_silhouette"]
    keys = extract(args.source / "tollwarden-poses.webp", 2, 5, silhouette)
    arc = extract(args.source / "tollwarden-look.webp", 2, 4, silhouette)
    motion = atlas["Motion"](149, 2, 8, 27, hover=13)
    lanes = atlas["draw_wildlife_lanes"](keys, motion)

    # The reflector and glass stay upright as the hood and faceplate turn.
    # Reflect the approved clockwise arc to cover the matching leftward angles.
    scale = atlas["register_wildlife_keys"](keys, motion)[0].height / keys[0].height
    gaze_keys = [*extraction["match_scale"](keys, arc), keys[-1]]
    gazes = [
        key.resize((round(key.width * scale), round(key.height * scale)), Image.Resampling.NEAREST)
        for key in gaze_keys
    ]
    pose = atlas["pose"]
    lanes[9] = [pose(key, motion) for key in gazes[:8]]
    lanes[10] = [pose(gazes[8], motion), *[pose(key, motion, mirror=True) for key in gazes[7:0:-1]]]
    atlas["save_atlas"]("wisp/stage-2", lanes, args.pets)


if __name__ == "__main__":
    main()
