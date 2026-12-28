# Lake reflection, 3D scene (38 s, 1080p)
Calm lake: regular reflection. Ripples: irregular reflection. i = r at every point, light drawn as waves.

Needs Python 3.13 with `bpy numba scipy pillow OpenEXR`, ffmpeg and Playwright. Copy the two Lexend fonts from `site/` as `400.woff2` and `700.woff2`.

1. `python scene.py 1 40 $PWD/full.exr` then `python env.py full.exr` (mountains, forest, sky)
2. `python side.py full.exr` and `python lakeshot.py` (water)
3. `node cap.js` then `bash fin.sh` (light waves, captions, joining)
