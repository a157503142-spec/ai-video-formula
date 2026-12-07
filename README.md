# The 3-Lock Formula for AI Animation Video

A repeatable recipe for short AI animation that another creator can rerun
the next day and get the same character, the same sound and the same look.
It locks three things and never lets them change between scenes: the
character, the sound, and the visual quality.

Entry for the make.fun bounty "Best AI Video Formula for Animation — Lock
Character, Sound & Quality"
(https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

## What is here

- `FORMULA.md` — the formula itself: prompt template, character lock,
  sound lock, quality lock, workflow, tool chain with exact settings,
  scene-by-scene application to the example story (Milo the Orange Cat
  and the Rain Lantern), and how consistency carries from scene to scene.
- `main.py` — prints `FORMULA.md` to stdout, byte for byte.
  No network, no randomness, no clock: two runs print the same bytes.

## Run it

```text
python3 main.py
```

Requires Python 3.13. No dependencies, no environment secrets, nothing
outside this repository.

## The formula in one paragraph

Write the character sheet and the style line once, then paste them
word-for-word into every prompt. Fix one seed and carry one reference
image through every scene. Give each character exactly one voice and one
music plan. Shoot every scene longer than you need and keep only the best
stretch. Check each take frame by frame and by listening before you
accept it, fix in post first, and regenerate only when no fix exists.
Chain scenes with the tail frame of one becoming the first frame of the
next.

## License

MIT. See `LICENSE`.
