# lauren-lily-bouquet

A romantic generative ASCII lily bouquet for Lauren — a Santa-wish
mini website. The whole bouquet is drawn from her name and nicknames
(`lauren`, `ren`, `renn`, `renrenn`, `garcia`) as letter-art, with a
living morpho butterfly that writes her name in the air, falling
petals and names, sparkles, tap fireworks, and Christmas background
music ("We Wish You a Merry Christmas", music-box style).

**Live:** https://sojujuu.github.io/lauren-lily-bouquet/
**Repo:** https://github.com/sojujuu/lauren-lily-bouquet
**Full build log + reusable recipe:** [DOCUMENTATION.md](DOCUMENTATION.md)

On-screen wording (locked):
- `Merry Christmas, Lauren`
- `a santa wish for Lauren`
- `may dala si santa para sa'yo, Lauren` — Tagalog: "Santa brought
  something for you, Lauren"
- `ju, ang santa mo` — Tagalog: "ju, your Santa" (fades in after the
  may-dala line, then stays)

Interaction: drag to orbit, pinch/wheel to zoom, tap for fireworks,
replay button bottom-right, clean tooltip at the bottom, 9:16 phone
frame. Music starts on first tap/drag (browsers block autoplay);
loudness is controlled by the phone's hardware volume buttons —
there is deliberately no volume/mute UI on screen.

## Tech stack

| Layer | Tech | Role |
|---|---|---|
| Scene generation | Python 3.13, NumPy | Builds the 3D point cloud: lilies, wrap, ribbon, leaves, butterfly |
| Still render (dev) | Pygame (pygame-ce), Pillow | PNG preview while tuning |
| Point export | Python + gzip + base64 | Packs ~98k points into the page |
| Front end | Vanilla JS + Canvas 2D, single `index.html` | Letter-cell renderer, orbit/pinch, animation, effects |
| Music | WebAudio API (oscillator synth) | Music-box melody in code, no audio file |
| Hosting | GitHub Pages (`main`, root) | Free static hosting, one shareable link |
| Workflow | Kiro IDE + Git (`dev` working, `main` production) | Local implementation via prompt + zip |

No framework, no build step, no server, no runtime dependencies.
`index.html` (~900 KB, point data packed inside) is self-contained.

### How it renders
1. `src/lauren_lily_bouquet.py` builds the scene as 3D points with
   color + material kind (petal, leaf, paper, ribbon, butterfly).
2. `src/butterfly_build.py` builds an anatomical morpho: traced wing
   outlines, blue upperside, brown eyespotted underside, segmented
   body, clubbed antennae.
3. `src/export_points.py` subsamples/packs the cloud (gzip + base64)
   into `src/interactive-template.html`, producing `index.html`.
4. Browser projects points through an orbit camera, bins them into a
   letter grid (132x235; butterfly on finer 264x470 subgrid), keeps
   nearest point per cell, draws a name token by brightness tier.
   Real 3D depth/lighting, drawn entirely with her name.

## Repository structure

```
lauren-lily-bouquet/
├── index.html                  <- final page, GitHub Pages serves this
├── README.md                   <- this file
├── DOCUMENTATION.md            <- full build log + reusable recipe
├── requirements.txt            <- numpy, pygame-ce, Pillow
├── .gitignore                  <- .venv/, __pycache__/, .DS_Store
└── src/
    ├── lauren_lily_bouquet.py  <- scene generator
    ├── butterfly_build.py      <- anatomical morpho builder
    ├── export_points.py        <- packs point cloud into the page
    └── interactive-template.html <- page template (UI/animation/music)
```

Local folder: `/Users/julius/project/christmas/lily-bouquet-test`
(folder name predates the repo rename to `lauren-lily-bouquet`).

## Run locally

No extension needed in Kiro/VS Code:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

Regenerate after editing Python/template:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 src/export_points.py
```

## Deploy

1. Work on `dev`, commit, push.
2. Merge `dev` -> `main` (pull request).
3. GitHub Pages: Settings -> Pages -> Deploy from branch `main`, `/ (root)`.
4. Live in ~1 minute: https://sojujuu.github.io/lauren-lily-bouquet/
   (hard-refresh if cached).

## Credit

Built on the published lily-bouquet code by Halil Colak
(diamondart.dev) — https://halilcolak.com/kaynak-kodlar/lilyum-buketi —
used as the base and customized: name tokens, anatomical butterfly,
interactive orbit renderer, atmosphere, wording, music. Credit lives
here and in code comments only, never on the artwork.
