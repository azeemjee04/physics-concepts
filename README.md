# video-file-extraction-from-macbook

Physics lesson videos and the code that draws them.

## Videos (`videos/`)

| File | What it is |
|---|---|
| `Why_Sun_Looks_Red_at_Sunset_Azeem_Red_Sun.mp4` | **Latest sunset lesson** (3:18): own voice, Urdu captions, simulation, red Sun at sunset |
| `Why_Sun_Looks_Red_at_Sunset_Azeem_Full_Simulation.mp4` | Earlier: Sun still white in the main diagram |
| `Why_Sun_Looks_Red_at_Sunset_Azeem_with_Simulation.mp4` | Earlier: simulation in three places only |
| `Why_Sun_Looks_Red_at_Sunset_Azeem_Corrected.mp4` | Earlier: violet corrected as the shortest wavelength, no simulation |
| `Why_Sun_Looks_Red_at_Sunset_Azeem.mp4` | First version: says blue is the shortest wavelength (wrong, it is violet) |
| `Electromagnetic_Induction_Photo_Version.mp4` | Electromagnetic induction (2:00), photo of the teacher, computer voice |
| `Electromagnetic_Induction_Grade12.mp4` | The same lesson with a cartoon teacher |

## Source

- `sunset-red-sun/`: the latest sunset lesson. `scene.html` draws every frame, `voice.wav` is the edited narration, `data.js` holds the caption times, `caps.txt` the captions.
- `electromagnetic-induction/`: the cartoon and photo versions, and `Voice_Script.txt`.
- `object-colours/index.html`: interactive simulation of why objects look red, blue, white or black. Open it in a browser.
- `offline-simulations/`: single-file simulations. Download one and double-click it; no internet needed.

To rebuild the sunset video you need Node.js with Playwright (Chromium) and ffmpeg:

```bash
cd sunset-red-sun && bash build.sh
```

`prep.py` made `voice.wav` and `data.js` from the original recordings, which are not in this repository, so it will not run as it is.

- `scattering-waves-3d/`: source of the 3D lesson "Scattering with waves" (film, simulation, captions and speaking guide). Build with `npm install` and `bash build.sh`.

- `scattering-lab/`: source of the hands-on Scattering Lab. `python3 build.py` puts the same Lab on every scattering address that was already shared (list `PAGES` in `build.py`), so an old link always opens the newest version.

- `older-simulations/`: earlier versions of the scattering simulations, kept for reference. `scattering-3d/` is the source of one of them.

- `labs/`: source of the Reflection, Mirage and Colour Labs. `core.js` is shared, `help.json` holds the "How to use" description of every Lab (buttons and labels are in English, descriptions in Roman Urdu with English terms). `python3 build.py` writes them to `offline-simulations/` on the addresses that were already shared.

- `index.html` + `site/`: the home page and its pictures and fonts.

- `lectures/`: the Video Lectures part of the app (its own look), with a banner for every lecture that opens on YouTube.

- `entry-test/`: the Entry Test part of the app (its own look). One sample question for now: answer, then Reason or a live board Explanation. The question bank is not kept in this public repository.

- `manifest.webmanifest`, `sw.js`, `offline.html`, `404.html`: make the website an app that installs on a phone and opens without internet.

- `tools/publish.py`: **run it after any change of a published page.** It writes the security policy (only the page's own scripts may run) into every page and the file list into `sw.js`. `python3 tools/publish.py --check` tells whether everything is up to date.
