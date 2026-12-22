#!/usr/bin/env python3
"""Build Fennelark's v2 atlas from the ten saved key poses."""

from pathlib import Path
from runpy import run_path


def main():
    scripts = Path(__file__).resolve().parent
    pets = scripts.parent / "pets"
    atlas = run_path(str(scripts / "assemble-collection-refresh.py"))
    extract = run_path(str(scripts / "assemble-shore-and-dunes.py"))["extract_sheet"]
    keys = extract(pets / "fennelark" / "pose-keys.webp", 2, 5, atlas["largest_silhouette"])
    motion = atlas["Motion"](132, 2, 9, 30)
    atlas["save_atlas"]("fennelark", atlas["draw_wildlife_lanes"](keys, motion), pets)


if __name__ == "__main__":
    main()
