# Tollwarden source art

Tollwarden takes Wisp's brass housing, blue flame and stitched hood into a heavier storm-signal form. The fluted brass reflector changes the outline, while the bell tassels give the cape a visible swing.

The two transparent sheets were drawn with built-in ImageGen using [Wisp's base image](../base.png) as the identity reference.

- [Motion poses](tollwarden-poses.webp) contain the neutral pose, two right glides, greeting, jump apex, disappointment, waiting, work, gaze up and gaze down.
- [Rightward gaze arc](tollwarden-look.webp) keeps the reflector and glass upright while the faceplate and hood turn from up through right to nearly down. The leftward directions mirror that arc.

With Python and Pillow installed, run this command from the repository root to rebuild the second atlas.

```bash
python3 scripts/assemble-tollwarden.py pets/wisp/art pets
```
