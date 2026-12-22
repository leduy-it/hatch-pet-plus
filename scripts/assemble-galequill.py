#!/usr/bin/env python3
"""Rebuild Galequill's Codex atlas and GIFs from its ten key poses."""

from pathlib import Path
from runpy import run_path


def main():
    scripts = Path(__file__).resolve().parent
    pets = scripts.parent / "pets"
    pack = pets / "galequill"
    atlas = run_path(str(scripts / "assemble-collection-refresh.py"))
    extract = run_path(str(scripts / "assemble-shore-and-dunes.py"))["extract_sheet"]
    preview_tools = run_path(
        str(scripts.parent / "plugins/hatch-pet-plus/skills/hatch-pet/scripts/render_animation_previews.py")
    )

    keys = extract(pack / "pose-keys.webp", 2, 5, atlas["largest_silhouette"])
    motion = atlas["Motion"](132, 2, 8, 29)
    frames = atlas["draw_wildlife_lanes"](keys, motion)

    neutral, _, _, _, _, _, _, brace, _, _ = atlas["register_wildlife_keys"](keys, motion)
    pose = atlas["pose"]
    frames[7] = [
        pose(neutral, motion, stretch=-3),
        pose(brace, motion, stretch=7, lean=-2),
        pose(brace, motion, lean=-5),
        pose(brace, motion, stretch=-2, lean=-6),
        pose(brace, motion, stretch=3, lean=-3),
        pose(neutral, motion, stretch=-4),
    ]
    atlas["save_atlas"]("galequill", frames, pets)

    save_preview = preview_tools["save_preview"]
    durations = preview_tools["ROW_DURATIONS"]
    save_preview(frames[4], durations["jumping"], pack / "jump.gif")
    save_preview(frames[7], durations["running"], pack / "gust-brace.gif")

    demo_states = ("idle", "running-right", "waving", "jumping", "running")
    demo = []
    timing = []
    for state in demo_states:
        demo.extend(frames[atlas["STATES"].index(state)])
        timing.extend(durations[state])
    save_preview(demo, timing, pack / "demo.gif")


if __name__ == "__main__":
    main()
