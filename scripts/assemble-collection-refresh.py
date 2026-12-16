#!/usr/bin/env python3
"""Build the refreshed collection from four approved key poses per character."""

from argparse import ArgumentParser
from collections import deque
from dataclasses import dataclass
from pathlib import Path
from statistics import median
from math import cos, pi, sin

from PIL import Image, ImageDraw, ImageOps


CELL_WIDTH = 192
CELL_HEIGHT = 208
GROUND = 200
COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8)
STATES = ("idle", "running-right", "running-left", "waving", "jumping", "failed", "waiting", "running", "review")
GROUPS = (
    ("bot-3d-toy", "bot-clay", "bot-flat-vector", "bot-pixel"),
    ("bot-plush", "bot-sticker", "blip", "kiln"),
    ("inko", "mossback", "nimbus", "pip"),
    ("firetail", "dewel", "volt/stage-1", "volt/stage-2"),
    ("blip/stage-2",),
)


@dataclass(frozen=True)
class Motion:
    """Small movement ranges in encoded cell pixels."""

    height: int
    breathing: int
    stride: int
    jump: int
    hover: int = 0


MOTIONS = {
    "bot-3d-toy": Motion(147, 1, 6, 22),
    "bot-clay": Motion(137, 2, 4, 18),
    "bot-flat-vector": Motion(144, 1, 7, 23),
    "bot-pixel": Motion(144, 1, 4, 22),
    "bot-plush": Motion(139, 3, 5, 20),
    "bot-sticker": Motion(145, 2, 7, 24),
    "blip": Motion(125, 5, 9, 32),
    "blip/stage-2": Motion(144, 4, 7, 25, 13),
    "kiln": Motion(141, 2, 4, 16),
    "inko": Motion(147, 3, 8, 29),
    "mossback": Motion(137, 2, 3, 14),
    "nimbus": Motion(135, 4, 6, 22, 9),
    "pip": Motion(135, 3, 6, 28),
    "firetail": Motion(129, 2, 9, 23),
    "dewel": Motion(141, 3, 5, 25),
    "volt/stage-1": Motion(138, 3, 7, 30),
    "volt/stage-2": Motion(145, 2, 5, 21),
}

WILDLIFE_MOTIONS = {
    "mistrill": Motion(123, 3, 8, 24),
    "mistrill/stage-2": Motion(143, 2, 5, 19),
    "bramblekin": Motion(128, 2, 4, 19),
    "bramblekin/stage-2": Motion(153, 2, 3, 12),
    "cinderfin": Motion(121, 2, 9, 27),
    "cinderfin/stage-2": Motion(145, 2, 7, 19),
    "lumenwing": Motion(145, 3, 11, 23, 12),
    "basaltuff": Motion(133, 1, 4, 16),
    "kitewisp": Motion(143, 3, 13, 26, 11),
}


def largest_silhouette(sprite):
    """Drop stray alpha pixels outside the generated character."""
    alpha = sprite.getchannel("A").point(lambda opacity: 255 if opacity >= 164 else 0)
    data = bytearray(alpha.tobytes())
    width, height = alpha.size
    best = []
    for seed in range(len(data)):
        if not data[seed]:
            continue
        data[seed] = 0
        pending = deque([seed])
        component = [seed]
        while pending:
            index = pending.popleft()
            y, x = divmod(index, width)
            for near_y in range(max(0, y - 1), min(height, y + 2)):
                for near_x in range(max(0, x - 1), min(width, x + 2)):
                    neighbor = near_y * width + near_x
                    if data[neighbor]:
                        data[neighbor] = 0
                        component.append(neighbor)
                        pending.append(neighbor)
        if len(component) > len(best):
            best = component
    if len(best) < 300:
        raise ValueError("Source cell does not contain a complete silhouette")
    standalone = bytearray(len(data))
    for index in best:
        standalone[index] = 255
    mask = Image.frombytes("L", alpha.size, bytes(standalone))
    result = Image.new("RGBA", sprite.size)
    result.paste(sprite.convert("RGB"), (0, 0), mask)
    return result.crop(mask.getbbox())


def cell(sheet, row, col, rows, columns=4):
    left = round(col * sheet.width / columns)
    right = round((col + 1) * sheet.width / columns)
    top = round(row * sheet.height / rows)
    bottom = round((row + 1) * sheet.height / rows)
    return sheet.crop((left, top, right, bottom))


def register_keys(keys, motion):
    reference_height = median(sprite.height for sprite in keys)
    scale = min(motion.height / reference_height, 160 / max(sprite.width for sprite in keys))
    return tuple(
        sprite.resize((round(sprite.width * scale), round(sprite.height * scale)), Image.Resampling.NEAREST)
        for sprite in keys
    )

def register_wildlife_keys(keys, motion):
    scale = min(
        motion.height / median(sprite.height for sprite in keys),
        158 / max(sprite.width for sprite in keys),
        (GROUND - motion.hover - motion.jump - 7) / max(sprite.height for sprite in keys),
    )
    return tuple(
        sprite.resize((round(sprite.width * scale), round(sprite.height * scale)), Image.Resampling.NEAREST)
        for sprite in keys
    )


def pose(sprite, motion, *, rise=0, stretch=0, lean=0, mirror=False):
    if mirror:
        sprite = ImageOps.mirror(sprite)
    height = sprite.height + stretch
    width = sprite.width - round(stretch * 0.25)
    sprite = sprite.resize((width, height), Image.Resampling.NEAREST)
    result = Image.new("RGBA", (CELL_WIDTH, CELL_HEIGHT))
    left = (CELL_WIDTH - width) // 2
    top = GROUND - motion.hover - rise - height
    if top < 3 or left - abs(lean) < 3:
        raise ValueError(f"Pose exceeds its sprite cell ({left=}, {top=}, {lean=})")
    if lean == 0:
        result.paste(sprite, (left, top))
    else:
        # The feet hold their ground while the upper silhouette follows through.
        for y in range(height):
            drift = round(lean * (1 - y / height) ** 2)
            result.paste(sprite.crop((0, y, width, y + 1)), (left + drift, top + y))
    return result


def draw_lanes(keys, motion):
    neutral, first_step, second_step, greeting = register_keys(keys, motion)
    gait = (first_step, first_step, second_step, second_step) * 2
    steps = (0, motion.stride // 2, motion.stride, motion.stride // 2) * 2
    phase = (0, 1, 1, 0, -1, -1)
    return [
        [pose(neutral, motion, stretch=breath * motion.breathing,
              rise=max(breath, 0) if motion.hover else 0) for breath in phase],
        [pose(key, motion, rise=rise, lean=1 + index % 2)
         for index, (key, rise) in enumerate(zip(gait, steps))],
        [pose(key, motion, rise=rise, lean=-1 - index % 2, mirror=True)
         for index, (key, rise) in enumerate(zip(gait, steps))],
        [pose(neutral, motion), pose(greeting, motion, lean=2),
         pose(greeting, motion, lean=-2, stretch=2), pose(neutral, motion)],
        [pose(neutral, motion, stretch=-5),
         pose(neutral, motion, rise=motion.jump // 2, stretch=2),
         pose(greeting, motion, rise=motion.jump, stretch=-2),
         pose(neutral, motion, rise=motion.jump // 2, stretch=1),
         pose(neutral, motion, stretch=-4)],
        [pose(neutral, motion, stretch=-drop, lean=lean)
         for drop, lean in ((0, 0), (4, -4), (7, -2), (10, 1), (10, 2), (7, 1), (5, -1), (2, 0))],
        [pose(key, motion, lean=tilt, stretch=tilt // 2)
         for key, tilt in ((neutral, 0), (neutral, 5), (greeting, 4), (greeting, 1), (neutral, -2), (neutral, 0))],
        [pose(neutral, motion, lean=tilt, stretch=-drop)
         for drop, tilt in ((3, 4), (4, 6), (3, 6), (4, 5), (3, 5), (3, 4))],
        [pose(neutral, motion, lean=tilt, stretch=height)
         for tilt, height in ((-5, 0), (-7, 1), (-3, 2), (3, 1), (6, 0), (1, 0))],
    ]


def draw_looks(keys, motion):
    neutral, side, _, _ = register_keys(keys, motion)
    frames = []
    for index in range(16):
        direction = index * pi / 8
        horizontal = sin(direction)
        vertical = cos(direction)
        sprite = side if abs(horizontal) > 0.68 else neutral
        frames.append(pose(sprite, motion, lean=round(horizontal * 7),
                           stretch=round(vertical * 6), mirror=horizontal < -0.68))
    return frames[:8], frames[8:]

def draw_wildlife_lanes(keys, motion):
    neutral, first, second, wave, jump, sad, waiting, work, up, down = register_wildlife_keys(keys, motion)
    gait = (first, first, second, second) * 2
    steps = (0, motion.stride // 2, motion.stride, motion.stride // 2) * 2
    lean = (0, 2, 3, 1, 0, 2, 3, 1)
    phase = (0, 1, 1, 0, -1, -1)
    heights = (0, motion.jump // 2, motion.jump, motion.jump // 2, 0)
    lanes = [
        [pose(neutral, motion, stretch=breath * motion.breathing,
              rise=max(breath, 0) if motion.hover else 0) for breath in phase],
        [pose(key, motion, rise=rise, lean=tilt) for key, rise, tilt in zip(gait, steps, lean)],
        [pose(key, motion, rise=rise, lean=-tilt, mirror=True)
         for key, rise, tilt in zip(gait, steps, lean)],
        [pose(neutral, motion), pose(wave, motion, lean=2),
         pose(wave, motion, lean=-2, stretch=1), pose(neutral, motion)],
        [pose(key, motion, stretch=size, rise=rise)
         for key, size, rise in zip((neutral, neutral, jump, jump, neutral), (-5, 2, 0, -3, -4), heights)],
        [pose(key, motion, stretch=-drop, lean=tilt) for key, drop, tilt in (
            (neutral, 2, 0), (sad, 1, -2), (sad, 3, -3), (sad, 4, -1),
            (sad, 4, 1), (sad, 2, 1), (sad, 0, 0), (neutral, 2, 0),
        )],
        [pose(waiting, motion, lean=tilt, stretch=size) for tilt, size in (
            (0, 0), (2, 1), (3, 2), (1, 1), (-1, 0), (0, -1),
        )],
        [pose(work, motion, lean=tilt, stretch=size) for tilt, size in (
            (1, 0), (3, -1), (5, -2), (3, -1), (1, 0), (2, 1),
        )],
        [pose(key, motion, lean=tilt) for key, tilt in (
            (waiting, 0), (waiting, 3), (down, 2), (down, 0), (waiting, -2), (waiting, -1),
        )],
    ]
    looks = []
    for index in range(16):
        horizontal = sin(index * pi / 8)
        vertical = cos(index * pi / 8)
        if abs(horizontal) > 0.80:
            key, mirror = first, horizontal < 0
        elif vertical > 0:
            key, mirror = up, horizontal < -0.2
        else:
            key, mirror = down, horizontal < -0.2
        looks.append(pose(key, motion, lean=round(horizontal * 7),
                          stretch=round(vertical * 2), mirror=mirror))
    return [*lanes, looks[:8], looks[8:]]


def save_atlas(pet, frames, root):
    if tuple(map(len, frames)) != COUNTS:
        raise ValueError(f"{pet}: unexpected animation row lengths")
    atlas = Image.new("RGBA", (8 * CELL_WIDTH, 11 * CELL_HEIGHT))
    for row, lane in enumerate(frames):
        for col, frame in enumerate(lane):
            atlas.paste(frame, (col * CELL_WIDTH, row * CELL_HEIGHT))
    filename = f"{pet}.webp" if "/" in pet else f"{pet}/spritesheet.webp"
    output = root / filename
    output.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(output, lossless=True, exact=True, quality=90, method=5)
    return frames

def build_wildlife(source_root, pets_root):
    samples = []
    for pet, motion in WILDLIFE_MOTIONS.items():
        basename = pet.replace("/", "-")
        sheet = Image.open(source_root / f"{basename}.webp").convert("RGBA")
        keys = [
            largest_silhouette(cell(sheet, row, col, 2, columns=5))
            for row in range(2) for col in range(5)
        ]
        frames = save_atlas(pet, draw_wildlife_lanes(keys, motion), pets_root)
        samples.append((pet, frames[0][0]))
    return samples


def save_sample(samples, output):
    width, height = 148, 166
    page = Image.new("RGB", (width * 6, height * ((len(samples) + 5) // 6)), "#273243")
    labels = ImageDraw.Draw(page)
    for index, (name, sprite) in enumerate(samples):
        x, y = index % 6 * width, index // 6 * height
        sprite = sprite.resize((width, height - 9), Image.Resampling.NEAREST)
        page.paste(sprite, (x, y), sprite)
        labels.text((x + 6, y + height - 13), name, fill="#efebe0")
    page.save(output)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("keys", type=Path, help="Directory with lineups 1.webp to 5.webp")
    parser.add_argument("pets", type=Path, help="Destination pets directory")
    parser.add_argument("--sample", type=Path)
    parser.add_argument("--wildlife", action="store_true", help="Build the ten-pose wildlife packs")
    args = parser.parse_args()
    if args.wildlife:
        samples = build_wildlife(args.keys, args.pets)
        if args.sample:
            save_sample(samples, args.sample)
        return
    samples = []
    for index, group in enumerate(GROUPS, 1):
        sheet = Image.open(args.keys / f"{index}.webp").convert("RGBA")
        for row, name in enumerate(group):
            keys = [largest_silhouette(cell(sheet, row, col, len(group))) for col in range(4)]
            if name == "firetail":
                keys[1:3] = [ImageOps.mirror(sprite) for sprite in keys[1:3]]
            motion = MOTIONS[name]
            frames = save_atlas(name, [*draw_lanes(keys, motion), *draw_looks(keys, motion)], args.pets)
            samples.append((name, frames[0][0]))
    if args.sample:
        save_sample(samples, args.sample)


if __name__ == "__main__":
    main()
