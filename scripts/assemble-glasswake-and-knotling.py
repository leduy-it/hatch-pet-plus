#!/usr/bin/env python3
"""Build the Glasswake and Knotling atlases from their ImageGen pose sheets."""

from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("pets", type=Path)
    args = parser.parse_args()

    scripts = Path(__file__).parent
    atlas = run_path(str(scripts / "assemble-collection-refresh.py"))
    extract_sheet = run_path(str(scripts / "assemble-shore-and-dunes.py"))["extract_sheet"]
    Motion = atlas["Motion"]
    motions = {
        "glasswake": Motion(126, 5, 11, 26, hover=22),
        "knotling": Motion(112, 2, 5, 17),
    }
    for name, motion in motions.items():
        poses = extract_sheet(args.source / f"{name}.webp", 2, 5, atlas["largest_silhouette"])
        atlas["save_atlas"](name, atlas["draw_wildlife_lanes"](poses, motion), args.pets)


if __name__ == "__main__":
    main()
