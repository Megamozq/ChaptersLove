# ChaptersLove

An interactive pixel-art love story with two routes, made for two real people.

## Just open it

Double-click **`ChaptersLove.html`** (or build it with `npm run build:single`). The whole experience (art, music, both routes) is packed inside that one file and works offline.

## Run the project

You need [Node.js](https://nodejs.org) 20.19 or newer.

- Windows: double-click `START.bat`
- Any system: `npm install`, then `npm run dev`, and open <http://localhost:5173>

| Command | What it does |
| --- | --- |
| `npm run dev` | Development server with live reload |
| `npm run build` | Production build in `dist/` |
| `npm run preview` | Serves the production build at <http://localhost:4173> |
| `npm run build:single` | One self-contained file, `dist-single/index.html` |
| `npm run assets` | Repaints all sprites and backgrounds and re-renders the music (Python 3 with `pillow` and `numpy`, plus `ffmpeg`) |

## Put it online

- **Netlify Drop:** run `npm run build`, then drag the `dist` folder onto <https://app.netlify.com/drop>.
- **Vercel or Netlify from Git:** build command `npm run build`, output folder `dist`.
- **GitHub Pages:** already set up. Every push to `main` rebuilds and publishes the site (`.github/workflows/pages.yml`).

These sites are public to anyone who has the address.

## Change things

| To change | Edit |
| --- | --- |
| Any words: dialogue, captions, buttons | `src/data/story.ts` |
| Scene order, transition styles | `src/data/scenes.ts` |
| Length or camera of a memory | `duration` and `init()` in `src/scenes/<Scene>/index.ts` |
| Faces, hair, clothes, poses | `tools/rig.py`, `tools/bake_characters.py`, then `npm run assets` |
| Places | `tools/bg_story.py`, `tools/bg_no.py`, then `npm run assets` |
| Music and sounds | `tools/make_audio.py`, then `npm run assets` |

The font includes Cyrillic, so the story can be translated into Russian or Kazakh in `story.ts`. Check Kazakh-specific letters after translating.

## How it is built

- React, TypeScript, Vite, Tailwind CSS. Framer Motion animates the interface; GSAP timelines drive every camera move.
- `components/SceneRenderer/Stage.ts` owns a single canvas. Scenes paint a 480 x 420 pixel world and the camera scales a window of it to the screen.
- `components/HydrangeaTransition/engine.ts` is one configurable transition with eight variants (`bottom`, `edges`, `sky`, `wave`, `camera`, `foreground`, `snowMorph`, `rainMorph`) and settings for direction, speed, density, colours, duration and camera drift.
- Characters are frame-based sprite sheets (`assets/characters`). Bodies and heads are separate sheets, so any expression works with any pose.
- Particles are functions of time: nothing accumulates in memory.

All art and music was made for this project. No stock images, samples or commercial songs. The font is Pixelify Sans (SIL Open Font License).
