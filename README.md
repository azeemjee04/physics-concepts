# video-file-extraction-from-macbook

Physics lesson videos and the code that draws them.

## Videos

The finished videos are on YouTube, not in this repository: https://www.youtube.com/channel/UCypXVC2DFAYmqxp3GYIxzwA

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

- `entry-test/`: the Entry Test part of the app (its own look). Only `20-questions/` is open to the public. `trial/` only leads there, so that old links still work. Its explanations are small interactive 3D lessons with voice; `three-parts.js` holds only the needed parts of three.js (MIT licence) and is loaded when a student opens an explanation. The question bank, the trial test and the list of units are not kept in this public repository.

- `manifest.webmanifest`, `sw.js`, `offline.html`, `404.html`: make the website an app that installs on a phone and opens without internet.

- `tools/publish.py`: **run it after any change of a published page.** It writes the security policy (only the page's own scripts may run) into every page and the file list into `sw.js`. `python3 tools/publish.py --check` tells whether everything is up to date.

- `physics-lab/`: the Physics Lab part (simulations, worksheets, topic finder). Old addresses such as `/#simulations` lead there.

- `admissions/`: admission news with links to the universities' own pages. All items are in `admissions/news.json`, which the moving news line on Home, Entry Test and Admissions also reads. `until` is the last day (Pakistan time) on which an item is shown; `checked` is the day the official pages were read. Put in only what an official page says, and only admission after Intermediate to MBBS, BDS, engineering and computer science at BS level; `syllabus` holds the entry test syllabi. `python3 tools/news_check.py` prints the date lines of the official pages.
- `admissions/criteria/`: merit formula and conditions of each university, with an aggregate calculator. The rules are in `admissions/criteria.json`: field, university, programme, parts of the formula (name, percent, kind), conditions, note, source, link. Put in only what an official page says, and change the "Read from the official pages on" date in the page after reading them again.

- `worksheets/source/questions_heart.py`, `build_heart.py`: worksheet of the video "How the Heart Pumps Blood". The pictures come from the film; the 3D model is BodyParts3D, (c) The Database Center for Life Science, and HuBMAP Human Reference Atlas, both CC BY 4.0, changed for the lesson.
