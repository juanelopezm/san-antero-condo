# Sources of the 3D tour

Not needed to run the site. These scripts build the model shown in `recorrido.html`.
Measurements come from `casa.jpeg` and `casa2.jpeg` (`cal.json` holds the solved
cameras); the back of the house, the grill corner and some furniture are approximate.

1. `uv venv -p 3.13 bv && uv pip install -p bv/bin/python bpy==5.3.1 numpy scipy pillow opencv-python-headless`
2. `bv/bin/python bake.py` (about 7 minutes on 4 cores) computes light and texture maps
3. `bv/bin/python pack.py arch rest mesh` writes `assets/3d/` (output path is at the top of the file)

`house.py` is the house, `env.py` the surroundings, `build.py` the materials.
Camera stops, captions and walking limits live in `assets/js/recorrido.js`.
