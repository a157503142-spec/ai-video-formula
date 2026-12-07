# The 3-Lock Formula for AI Animation Video

A repeatable recipe for short AI animation that another creator can rerun
the next day and get the same character, the same sound and the same look.
The rule is simple: lock three things and never let them change between
scenes — the character, the sound, and the visual quality. Everything else
(camera, motion, cutting) serves those three locks.

## 0. The formula in one paragraph

Write the character sheet and the style line once, then paste them
word-for-word into every prompt. Fix one seed and carry one reference image
through every scene. Give each character exactly one voice and one music
plan. Shoot every scene longer than you need and keep only the best stretch.
Check each take frame by frame and by listening before you accept it, fix in
post first, and regenerate only when no fix exists. Chain scenes with the
tail frame of one becoming the first frame of the next.

## 1. The prompt template

Copy this template for every scene. The locked lines are copied
byte-for-byte. Only the SCENE block changes.

```
[STYLE — copy verbatim, every scene]
Pixar-style 3D animation, soft warm lighting, gentle rounded shapes,
clean simple backgrounds, highly detailed fur, warm gold and cool blue
palette, 9:16 vertical, 24 fps

[CHARACTER — copy verbatim, every scene]
Milo, a small orange tabby cat with big round green eyes, soft striped
orange fur, a blue knitted scarf around his neck, small pink nose,
gentle curious expression

[SCENE — this is the only block that changes]
<one place, one action, one change of light or mood, in two sentences>

[CAMERA — one choice per shot]
<low tracking shot / slow push-in / wide shot; one subject in frame>

[MOTION — one choice per shot]
<slow steady movement only; what moves and how fast, in one sentence>

[LIGHT — copy the palette, change only the key light]
<warm gold key light from the lantern / cool blue dusk light>
```

Rules for the template:

- The STYLE and CHARACTER blocks never change. If a word drifts, the
  character drifts.
- One subject per shot. Two characters share a frame only when the scene
  is about them together.
- One camera move per shot. A shot that pans and pushes and tilts at once
  is three shots fighting.
- No dialogue in the prompt. Dialogue lives in the voice table and the
  subtitle file, never in the picture prompt.

## 2. Character lock

Three anchors, used together. One anchor alone is not a lock.

1. Character sheet. One canonical description, written once and pasted
   verbatim into every prompt. Milo's sheet is the CHARACTER block above.
   Every supporting character gets one line the same way, for example:
   "Pip, a small grey rabbit with long ears and a tiny yellow raincoat."
   "Nori, a small brown sparrow with a red knitted cap."
   Nobody re-describes a character from memory. The sheet is the
   description.
2. Fixed seed. Seed 20261207 in every generation. If a tool takes no seed,
   the reference image below is the seed.
3. Reference image carried through every scene. Generate one approved
   character still first — Milo standing in the rain, front three-quarter
   view, scarf visible. Attach that same still as the image reference of
   every scene generation. Then chain frames: the tail frame of scene N is
   the first frame of scene N+1. The last frame you approved is the next
   frame you generate from, so the character cannot quietly change its
   face between scenes.

## 3. Sound lock

Sound is locked with a table, not with adjectives in the prompt.

Voice table (one voice per character, same voice in every scene):

| Character | Voice | Notes |
| Milo | warm soft meow, voice ID milo-warm | Same TTS voice or clone in every scene |
| Pip | soft high rabbit voice, voice ID pip-soft | Only in scene 3 |
| Nori | light chirpy sparrow voice, voice ID nori-light | Only in scene 3 |

Sound design (stated per scene, mixed the same way every time):

- Rain bed: soft steady rain, -24 dB, present in every scene.
- Piano theme: one gentle piano piece, C major, about 72 BPM, -18 dB
  under action, swelling once when the lantern lights.
- Foley: footsteps in puddles, paper lantern rustle, rain patter on the
  umbrella. Each foley sound is listed per scene before generation, so
  nothing is improvised in the mix.
- Keep the original audio. Never re-dub a clip into another voice or
  language: mouth and body movement were generated for the original
  sound. Any words go on as burned-in subtitles instead.

Music plan: one piano track for the whole film. It starts low in scene 1,
swells at the lantern lighting in scene 2, and returns to the opening
theme in scene 3. One track, one key, one tempo. No second track is
introduced halfway.

## 4. Quality lock

- Resolution and frame rate: 9:16 vertical, 720x1280 video, 24 fps.
  Stills for character sheets and first frames are 1080x1920.
- One style line: the STYLE block above, pasted verbatim into every
  prompt. One style for the whole film, never two.
- Motion settings: slow push-in only, at most a 10 percent scale change
  across a shot. No whip pans, no fast lateral moves, no handheld shake
  in a quiet scene. Motion strength low to medium. Movement must stay
  smooth enough that any single frame reads as a clean still.
- Shoot long, keep the best: generate 10 seconds per take and use the
  best 6 to 8 seconds. The extra seconds are the fault-tolerance margin:
  a flaw at the head or tail costs nothing because it is trimmed away.
- Lighting: soft warm key light, cool blue fill. The palette is warm gold
  against cool blue rain in every scene, so the film grades as one piece.

## 5. Workflow, step by step

1. Write the character sheet and the style line first. Approve them
   before anything else is generated.
2. Build a shot board before generating: one card per shot, each card
   carrying its first-frame image and its full prompt. Review the whole
   board. Generation starts only after the board is approved.
3. Generate the approved character reference still.
4. Generate scene by scene, first frame first. The tail frame of each
   accepted scene becomes the first frame of the next.
5. Verify every take frame by frame and by listening before accepting
   it. A take is accepted only when the picture and the sound both pass.
6. Fix in post first. Re-crop, re-grade, trim, or replace a sound before
   you regenerate. Regenerate only when no fix exists.
7. Assemble with hard cuts and short audio crossfades of 4 frames at
   each cut. No dissolves between scenes.
8. Final check: watch the whole cut once through and check the carry
   list at every seam before release.

## 6. Tool chain and exact settings

- Character sheet and first frames: image generator, 1080x1920,
  seed 20261207, reference still attached.
- Video: image-plus-text to video generator (Veo, Kling, or Hailuo
  class), 9:16, 720x1280, 24 fps, 10 seconds per take, motion
  low to medium, image reference attached.
- Voice: text-to-speech with fixed voice IDs from the voice table, or a
  cloned voice with the same ID in every scene.
- Edit: CapCut or ffmpeg. Hard cuts, 4-frame audio crossfades,
  subtitles burned in, export 720x1280, 24 fps.
- Mix levels: rain bed -24 dB, piano -18 dB, voices on top, foley at
  natural level. Same levels in every scene.

## 7. Applied to the example story: Milo the Orange Cat and the Rain Lantern

Milo, a small orange tabby cat with big green eyes and a blue knitted
scarf, finds a glowing paper lantern in the rain.

### Scene 1 — Milo walks alone through gentle rain, lantern unlit

- Goal: establish Milo, the rain, and the dark lantern as a question.
- First frame: Milo small in frame on a quiet wet street at dusk, back
  three-quarter view, walking away from camera. An unlit paper lantern
  hangs pale and dark from a low branch ahead.
- Prompt: STYLE block + CHARACTER block + "Milo walks alone down a quiet
  wet street in gentle rain at dusk. An unlit paper lantern hangs from a
  low branch ahead of him, pale and dark. Puddles reflect the cool blue
  street light." Camera: low tracking shot behind Milo at his height,
  slow push-in, Milo right of frame. Motion: slow steady walk, scarf
  swaying gently, rain falling straight down. Light: cool blue dusk
  light, soft and dim; the lantern stays dark.
- Sound: rain bed only, piano theme very low. No voice.
- Duration: generate 10 seconds, use the best 6 to 8 seconds.
- Carries to scene 2: tail frame is Milo standing before the lantern,
  reaching up toward it.

### Scene 2 — The lantern lights up warm gold and rain turns to sparkles

- Goal: the turn. Warmth enters the film.
- First frame: the tail frame of scene 1. Milo before the lantern.
- Prompt: STYLE block + CHARACTER block + "Milo stands before the paper
  lantern. The lantern lights up warm gold from inside, glowing softly.
  The rain around it turns into tiny sparkling golden light points
  drifting down. Milo looks up, big green eyes reflecting the warm
  gold." Camera: slow push-in from medium shot to close-up on Milo's
  face. Motion: the lantern glow brightens slowly over 2 seconds,
  sparkles drift down gently. Light: warm gold light from the lantern on
  Milo's face, cool blue rain light behind him.
- Sound: piano swells at the lighting moment, rain softens, sparkle
  chimes, Milo's warm meow once, voice ID milo-warm.
- Duration: generate 10 seconds, use the best 6 to 8 seconds.
- Carries to scene 3: tail frame is Milo holding the glowing lantern,
  warm light on his face.

### Scene 3 — Milo shares the light with his friends under one big umbrella

- Goal: the payoff. The light is shared.
- First frame: the tail frame of scene 2. Milo holding the glowing
  lantern.
- Prompt: STYLE block + CHARACTER block + "Milo holds the glowing paper
  lantern under one big umbrella with his friends Pip, a small grey
  rabbit with long ears and a tiny yellow raincoat, and Nori, a small
  brown sparrow with a red knitted cap. They huddle close together,
  warm gold light on all their faces, rain pattering on the umbrella
  above." Camera: wide shot first, then slow push-in to the group.
  Motion: gentle and still, umbrella steady, sparkles drifting down.
  Light: a warm gold circle of light under the umbrella, cool blue rain
  outside the circle.
- Sound: piano theme returns, rain patter on the umbrella, Pip and Nori
  each speak once in their fixed voices, Milo's warm meow answers.
- Duration: generate 10 seconds, use the best 6 to 8 seconds.
- Carries to the end: final tail frame is the wide shot, the warm circle
  of light in the rain, the film's closing image.

## 8. How consistency is carried from scene to scene

The carry list — six things that never change, checked at every seam:

1. The character sheet text, pasted verbatim.
2. The seed, 20261207.
3. The reference image, the same still attached to every scene.
4. The voice table, one voice per character.
5. The style line, pasted verbatim.
6. The palette and lighting, warm gold against cool blue rain.

Two mechanics do the carrying. First, the tail-frame rule: scene N+1
starts from the last approved frame of scene N, so the picture cannot
jump. Second, the seam check: before assembly, look at the last frame of
one scene and the first frame of the next side by side, and listen to the
last two seconds of one and the first two seconds of the next. The
character, the light and the sound must match across the cut. If they do
not, fix in this order: re-crop the frame, re-grade the light, adjust the
prompt wording, and only then regenerate.

## 9. Run-it-tomorrow checklist

- [ ] Character sheet and style line written and approved.
- [ ] Shot board built, one card per shot, first frame plus prompt.
- [ ] Reference still generated and attached to every scene.
- [ ] Seed 20261207 set everywhere.
- [ ] Voice table written, one voice per character.
- [ ] Scenes generated 10 seconds each, best 6 to 8 seconds kept.
- [ ] Every take checked frame by frame and by listening.
- [ ] Tail frame of each scene becomes the first frame of the next.
- [ ] Seam check passed at every cut.
- [ ] Final watch-through done, subtitles burned in, export 720x1280,
      24 fps.
