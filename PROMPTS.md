# Prompts used — Lauren lily bouquet

Reusable pattern: locked design + exact wording + zip location +
exact structure + verify-before-commit + stop before merge.

---

# Kiro prompt — Lauren lily bouquet, deploy the locked final

Copy everything below the line into Kiro chat, with `lauren-lily-final.zip`
in my Downloads folder and this repo open:
`/Users/julius/project/christmas/lily-bouquet-test`
(GitHub: https://github.com/sojujuu/lily-bouquet, branches: `dev` working, `main` production)

---

You are working in my repo `lily-bouquet-test`. The design is LOCKED and
approved by me. Do not redesign, reword, or "improve" anything visual.
Your job is only: install the final files in the right structure, verify,
commit to `dev`, then guide me to merge and deploy.

## Context
- A romantic generative ASCII lily bouquet page for Lauren.
- Tech stack: Python (NumPy/Pygame/Pillow) generates a 3D point cloud;
  one self-contained `index.html` (vanilla JS + Canvas, no framework,
  no build step) renders it with touch-orbit, pinch zoom, tap fireworks,
  a living morpho butterfly, falling petals/names, replay button.
- Locked wording, exact: "Merry Christmas, Lauren",
  "a santa wish for Lauren",
  "may dala si santa para sa'yo, Lauren",
  "ju, ang santa mo" (appears after the may-dala line, then stays).
- Bouquet material tokens only: lauren, ren, renn, renrenn, garcia.
- Credit for the original base code stays in README/code comments only,
  never on the artwork.

## Steps
1. Confirm current branch is `dev`. If not, switch to it.
2. Unzip `~/Downloads/lauren-lily-final.zip` to a temp folder.
3. Install files into exactly this structure:
   ```
   lily-bouquet-test/
   ├── index.html                  (from subproject-lily-test/lauren-3d/index.html)
   ├── README.md                   (from subproject-lily-test/lauren-3d/README.md)
   ├── requirements.txt            (keep existing)
   ├── .gitignore                  (keep existing, must ignore .venv/)
   └── src/
       ├── lauren_lily_bouquet.py
       ├── export_points.py
       ├── butterfly_build.py
       └── interactive-template.html
   ```
   `index.html` must be at repo root so GitHub Pages serves it directly.
   Do not commit `.venv/`, `__pycache__/`, or temp/unzipped leftovers.
4. Verify before committing:
   - `index.html` exists at root and is ~900 KB (data packed inside).
   - Open/serve it locally (e.g. `python3 -m http.server 8000`) and confirm:
     bouquet renders, drag rotates, pinch/wheel zooms, tap = fireworks,
     replay button (↺ bottom-right) restarts, tooltip visible at bottom,
     title + signature wording exact, 9:16 phone frame.
   - `git status` shows only: index.html, README.md, src/* (4 files).
5. Commit and push to `dev`:
   `git add . && git commit -m "lauren bouquet final" && git push origin dev`
6. Then stop and tell me, step by step, how to:
   - merge `dev` into `main` (pull request or local merge),
   - enable GitHub Pages (Settings → Pages → deploy from `main`, root),
   - confirm the live URL `https://sojujuu.github.io/lily-bouquet/`
     loads on a phone.
   Do not merge or change repo settings yourself without asking me first.

## Rules
- Never change locked wording, colors, butterfly behavior, or layout.
- If a file is missing from the zip, stop and tell me which one.
- Show me `git status` output before the commit.


---

# Kiro prompt — Lauren bouquet music update

Copy everything below the line into Kiro chat, with the new
`lauren-lily-final.zip` in Downloads and the repo open at
`/Users/julius/project/christmas/lily-bouquet-test`
(GitHub: sojujuu/lauren-lily-bouquet, live:
https://sojujuu.github.io/lauren-lily-bouquet/)

---

Update only. The design is locked; do not redesign or reword anything.
The only change in this zip: Christmas background music
"We Wish You a Merry Christmas", soft music-box style via WebAudio,
no audio file, no volume/mute UI (phone hardware volume controls it),
starts on first tap/drag because browsers block autoplay.

1. Switch to branch `dev`. Confirm with `git branch`.
2. Unzip `~/Downloads/lauren-lily-final.zip` to a temp folder.
   It contains `lily-bouquet-repo/` with:
   `index.html`, `README.md`, `src/lauren_lily_bouquet.py`,
   `src/export_points.py`, `src/butterfly_build.py`,
   `src/interactive-template.html`.
3. Copy those over the repo root, keeping exactly:
   ```
   index.html        (root — GitHub Pages serves this)
   README.md
   requirements.txt  (keep existing)
   .gitignore        (keep existing, ignores .venv/)
   src/              (the 4 files above)
   ```
   Do not commit `.venv/`, `__pycache__/`, or temp/unzipped leftovers.
4. Verify before committing:
   - `python3 -m http.server 8000`, open http://localhost:8000
   - Tap/drag: music starts. Phone/browser volume controls loudness.
   - Bouquet renders, drag rotates, pinch/wheel zooms, tap = fireworks,
     replay ↺ works, tooltip visible, title "Merry Christmas, Lauren",
     "may dala si santa para sa'yo, Lauren", then "ju, ang santa mo" stays.
   - No music icon/slider anywhere on screen.
5. Show me `git status` output. Then commit and push:
   `git add . && git commit -m "add christmas background music" && git push origin dev`
6. Stop there. Do not merge yourself. Tell me the exact steps to merge
   `dev` into `main` so GitHub Pages redeploys
   https://sojujuu.github.io/lauren-lily-bouquet/ with the music,
   and how to confirm the live site updated (hard refresh / wait ~1 min).

If any file is missing from the zip, stop and tell me which one.
