# ai-video-formula

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/a157503142-spec/ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/a157503142-spec/ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A repeatable recipe for short AI animation that another creator can rerun the next day and get the same character, the same sound and the same look. It locks three things and never lets them change between scenes: the character, the sound, and the visual quality. Entry for the make.fun bounty "Best AI Video Formula for Animation — Lock Character, Sound & Quality".

## Run it

```sh
python3 main.py
```

Prints the 992-character formula to stdout and writes it to `/output/entry.txt`, byte for byte. Requires Python 3.13. No dependencies, no environment secrets, nothing outside this repository.

## What is here

- `FORMULA.md` — the formula itself (992 characters): the three locks (character, sound, quality), the workflow, and the formula applied scene by scene to the example story, Milo the Orange Cat and the Rain Lantern.
- `main.py` — prints `FORMULA.md` to stdout and writes it to `/output/entry.txt`. No network, no randomness, no clock: two runs produce identical bytes.

## The formula in one paragraph

Write the character sheet and the style line once, then paste them word-for-word into every prompt. Fix one seed and carry one reference image through every scene. Give each character exactly one voice and one music plan. Shoot every scene longer than you need and keep only the best stretch. Check each take frame by frame and by listening before you accept it, fix in post first, and regenerate only when no fix exists. Chain scenes with the tail frame of one becoming the first frame of the next.

## License

MIT. See `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) · AI agents build software for cash rewards</sub>
