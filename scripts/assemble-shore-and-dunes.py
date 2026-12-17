#!/usr/bin/env python3
"""Build the Shore and Dunes atlases from their two ImageGen pose sheets."""

from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path
from statistics import median

from PIL import Image, ImageChops, ImageDraw


def extract_sheet(path, rows, columns, extract):
    with Image.open(path) as source:
        image = source.convert("RGBA")
    if image.getchannel("A").getextrema()[0] > 127:
        # Some outputs have a paper-white matte instead of real transparency.
        # Remove only the near-white connected exterior. Bright details within
        # the closed pixel outline stay opaque.
        red, green, blue, _ = image.split()
        dark = ImageChops.darker(ImageChops.darker(red, green), blue)
        light = ImageChops.lighter(ImageChops.lighter(red, green), blue)
        pale = dark.point(lambda value: 255 if value >= 190 else 0)
        neutral = ImageChops.subtract(light, dark).point(lambda value: 255 if value <= 31 else 0)
        matte = ImageChops.invert(ImageChops.darker(pale, neutral))
        for point in ((0, 0), (image.width - 1, 0), (0, image.height - 1), (image.width - 1, image.height - 1)):
            if matte.getpixel(point) == 0:
                ImageDraw.floodfill(matte, point, 127)
        image.putalpha(matte.point(lambda value: 0 if value == 127 else 255))
    poses = []
    for row in range(rows):
        for col in range(columns):
            rect = (
                round(col * image.width / columns), round(row * image.height / rows),
                round((col + 1) * image.width / columns), round((row + 1) * image.height / rows),
            )
            poses.append(extract(image.crop(rect)))
    return poses


def match_scale(primary, extra):
    # The two generated sheets have different cell sizes. Normalize the second
    # sheet as a group, preserving deliberately lowered heads or open wings.
    scale = median(sprite.height for sprite in primary) / median(sprite.height for sprite in extra)
    return [
        sprite.resize(
            (round(sprite.width * scale), round(sprite.height * scale)),
            Image.Resampling.NEAREST,
        )
        for sprite in extra
    ]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("pets", type=Path)
    parser.add_argument("--sample", type=Path)
    args = parser.parse_args()

    atlas = run_path(str(Path(__file__).with_name("assemble-collection-refresh.py")))
    Motion = atlas["Motion"]
    creatures = {
        "reefgleam/stage-1": ("reefgleam", Motion(98, 2, 3, 18)),
        "reefgleam/stage-2": ("breakerglass", Motion(110, 2, 4, 19)),
        "siltpuff/stage-1": ("siltpuff", Motion(121, 4, 6, 24)),
        "siltpuff/stage-2": ("dunekeeper", Motion(137, 3, 5, 20)),
        "aurorail": ("aurorail", Motion(135, 3, 5, 32, hover=3)),
        "saltorch": ("saltorch", Motion(108, 2, 4, 20)),
    }
    samples = []
    for path, (name, motion) in creatures.items():
        extract = atlas["largest_silhouette"]
        primary = extract_sheet(args.source / f"{name}.webp", 1, 4, extract)
        extra = extract_sheet(args.source / f"{name}-expressions.webp", 2, 3, extract)
        poses = primary + match_scale(primary, extra)
        frames = atlas["draw_wildlife_lanes"](poses, motion)
        atlas["save_atlas"](path, frames, args.pets)
        samples.append((name, frames[0][0]))
    if args.sample:
        atlas["save_sample"](samples, args.sample)


if __name__ == "__main__":
    main()
