# Documentation — Lauren Lily Bouquet (sub-project, concluded 2026-12-27)

Purpose: record exactly how this was built, from first setup to live
deployment, so the same recipe can be reused for someone else
(different name, flower, colors, wording, song).

Live: https://sojujuu.github.io/lauren-lily-bouquet/
Repo: https://github.com/sojujuu/lauren-lily-bouquet (public)
Local: /Users/julius/project/christmas/lily-bouquet-test
Machine: MacBook Pro, Python 3.13.3, Git 2.48.1, Kiro IDE (no VS Code)

---

## 1. Concept

- Generative ASCII bouquet: the flower is drawn entirely from the
  recipient's name/nicknames as letter-art. Material rule is strict:
  every word on every surface (petals, stems, leaves, wrap, ribbon,
  butterfly, falling petals/names) is her name or nickname, nothing
  else (never "lily", "leaf", "blue", etc.).
- Lauren tokens: lauren, ren, renn, renrenn, garcia
  (+ joined garcialauren / laurengarcia for trail/garland effects).
- Flower: pink stargazer lilies (Pinterest reference for shape/color).
- Technique/composition: diamondart.dev (Halil Colak) published
  lily code as base — see Credit in README. Only changes: lilies
  kept, Pinterest colorway, name material, plus everything below.
- Scene: touch-orbit 3D bouquet, living morpho butterfly writing
  "garcialauren" as a glowing trail, falling petals, falling names
  (garcia lauren / lauren / renn / renrenn), sparkles, tap fireworks,
  replay button, clean tooltip, 9:16 phone frame.
- Wording sequence: "Merry Christmas, Lauren" ->
  "a santa wish for Lauren" ->
  "may dala si santa para sa'yo, Lauren"
  (Tagalog: Santa brought something for you, Lauren) ->
  "ju, ang santa mo" (ju, your Santa) fades in after, then stays.
  Signature: white-to-pink gradient + dark stroke for readability.
- Music: "We Wish You a Merry Christmas", soft music-box WebAudio
  synth, starts on first tap/drag, phone volume buttons control it,
  no on-screen volume/mute UI.

## 2. Tech stack

- Python 3.13 + NumPy: 3D point-cloud scene generation
  (Bezier petals, dome arrangement 3+9 lilies, wrap, ribbon, leaves).
- pygame-ce + Pillow: still PNG render for tuning/preview.
- gzip + base64 packing: ~98k points (72k bouquet + 26k interior
  filler so top view is not hollow) embedded in one HTML file.
- Vanilla JS + Canvas 2D: letter-cell renderer. Grid 132x235,
  depth-nearest binning, token chosen by material + brightness tier.
  Butterfly on finer 264x470 subgrid so it reads as a living animal,
  not ~25 coarse letters.
- WebAudio oscillators (sine + harmonic, exponential decay):
  music-box melody, note table + [note, beats] song array.
- GitHub Pages: static hosting from main branch root.
- Kiro IDE: local implementation agent, driven by prompt + zip
  (preferred workflow: prompt file, not a list of terminal commands).

## 3. Setup, start to deployment (what actually happened)

### 3.1 Local environment (2026-12-26 night)
1. Folder: /Users/julius/project/christmas/lily-bouquet-test
2. `python3 -m venv .venv && source .venv/bin/activate`
   (a typo'd `.ven` folder was removed first)
3. `pip install numpy pygame-ce Pillow`
   (NumPy 2.5.5, pygame-ce 2.5.9, Pillow 13.0.0; import verified)
4. `requirements.txt` + `.gitignore` (.venv/, __pycache__/, *.pyc,
   .DS_Store) + neutral README.

### 3.2 GitHub repo
1. Public repo created by owner: originally `sojujuu/lily-bouquet`,
   later renamed `sojujuu/lauren-lily-bouquet` (Pages URL follows
   the repo name — rename before sharing the link!).
2. Local linked to origin; setup commit f3d02f2
   "chore: project setup" pushed to `main` and `dev`.
3. Branch model: `dev` = working, `main` = production/Pages.

### 3.3 Build iterations (2026-12-26 night -> 12-27)
1. Flat 2D canvas versions first — rejected: no depth/lighting,
   looked worse than the reference. Lesson: real 3D point cloud +
   camera + depth binning is the whole trick.
2. Adopted diamondart.dev published lily code as base
   (halilcolak.com/kaynak-kodlar/lilyum-buketi, still-frame Python),
   tokens swapped to Lauren's names, filler roses removed,
   HUD/credit removed from artwork (credit in README only).
3. Interactive layer added: point-cloud export + orbit renderer.
   AR camera version also built; touch-orbit chosen over AR.
4. Hollow top view fixed: interior filler core + denser cloud +
   pitch limit + cell backing.
5. Butterfly saga (many rejected versions — rules that survived):
   - Anatomical morpho, traced outlines, veins, black margin.
   - Fore+hind wing = ONE surface per side (no scissoring/lag).
   - Closed = wings pressed together (tall sail), NOT a V.
     V shape is basking, not closed.
   - Blue upperside / brown eyespotted underside, consistent by
     wing facing; blue disappears when closed.
   - Slow deep flap ~1 Hz, continuous; NO glide stall.
   - Flight only: no legs (scary), no perching, no proboscis.
   - Lively varying path (radius/height/speed), name trail.
6. Atmosphere: halo, sparkles, falling petal shapes, falling names,
   fireworks. Moon and garland arc added then REMOVED (cleaner).
   Santa emoji added then removed. Lesson: subtract, don't patch.
7. Text/readability passes: tooltip white on dark pill, permanent;
   may-dala bold white + shadow; signature gradient + stroke;
   stacked so nothing overlaps; replay triggers on pointerdown
   (stage pointer capture eats click events).
8. Sizing: stage width min(97vw, 470px), aspect-ratio 9/16.
   Do NOT size with 100dvh inside chat widgets (shrinks to thumbnail).
   Present mockups full-size interactable 9:16, never tiny/file-only.
9. Locked by owner 2026-12-27 ~01:21 WIB: "i like it lock this up".

### 3.4 First deployment (2026-12-27 morning)
1. Final zip (lauren-lily-final.zip) + Kiro prompt given to owner.
2. Owner ran prompt in Kiro: unzip, install structure
   (index.html root, src/*), verify, commit "lauren bouquet final"
   (d4dce8e) on dev, push.
3. Merged dev -> main via PR #1 (7b9f5d1, 01:35 WIB).
4. Repo renamed to lauren-lily-bouquet; Pages enabled
   (main, root). Live: https://sojujuu.github.io/lauren-lily-bouquet/
5. Verified live by fetching the page (title + tooltip present).

### 3.5 Music update (2026-12-27 midday)
1. Song candidates auditioned in a tap-to-listen player:
   Jingle Bells, We Wish You a Merry Christmas, Silent Night,
   Carol of the Bells, O Christmas Tree, Deck the Halls.
   Owner picked #2 We Wish You a Merry Christmas.
2. WebAudio music-box synth added to template; starts on first
   pointerdown (autoplay policy). Volume slider/mute UI built,
   then vertical auto-hide version, then REMOVED entirely at
   owner's call: phone hardware volume is enough, UI blocked text.
3. Same update flow: new zip + Kiro prompt -> dev commit ->
   merge main -> Pages redeploy.

## 4. Prompts used (reusable)

### 4.1 Kiro prompt — first deployment
See PROMPTS.md in this repo (full text preserved).

### 4.2 Kiro prompt — music update
See PROMPTS.md in this repo (full text preserved).

Prompt pattern that worked:
- State design is LOCKED, list exact wording, forbid redesign.
- Give zip location + exact target directory structure.
- Require verification steps before commit.
- Require git status shown before commit.
- Stop before merge; owner approves merge/deploy.
- If a file is missing, stop and report.

## 5. Recipe: make one for someone else

Change only these variables; keep the engine:

1. **Name material**: recipient name + nicknames list.
   Audit EVERY word surface against the list before presenting.
2. **Flower + colorway**: species (lily/rose/etc.), petal colors
   (edge/heart/throat/shadow), wrap + ribbon colors, background.
   Use a photo reference for flower shape only.
3. **Wording**: title, subtitle, message line, signature.
   Keep exact casing/punctuation once settled; Tagalog lines always
   paired with English meaning when proposing.
4. **Butterfly**: keep anatomy/flight rules (section 3.3.5);
   recolor if needed; trail writes recipient's full name.
5. **Song**: swap the [note, beats] array + beat length.
   Audition candidates first; owner picks by ear.
6. **Repo**: new public repo named for the recipient
   (Pages URL = sojujuu.github.io/<repo-name>), dev/main branches,
   index.html at root, src/ for Python + template.
7. **Flow**: mockup/preview full-size 9:16 in chat -> owner locks ->
   zip + Kiro prompt -> dev commit -> PR merge main -> Pages ->
   verify live URL -> send link.

Checklist before presenting any version:
- [ ] Animation actually runs; drag/pinch/tap/replay all work
- [ ] 9:16 phone frame; nothing cut, nothing overlapping
- [ ] Every material word is name/nickname only
- [ ] Tooltip readable + permanent; signature readable + stays
- [ ] Butterfly: one surface/side, closed=together, blue top /
      brown underside, no legs, no glide, no perch
- [ ] No clutter (no moon/emoji/garland unless asked)
- [ ] Music starts on first tap; no volume UI blocking text

## 6. Known limits

- Browsers block audio autoplay: music needs first tap/drag.
- Browsers cannot reliably detect phone hardware volume buttons.
- Letter-grid resolution caps detail; butterfly needs finer subgrid.
- GitHub Pages cache: allow ~1 min + hard refresh after deploy.
- Short custom URL would need a domain/redirect; Pages URL is the
  shareable link as-is.
