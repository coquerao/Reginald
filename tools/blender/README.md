# The 3D artwork

The background places are Blender renders made by these scripts (Reginald and everything else is real-time 3D; see `tools/cat`). Everything here that isn't a moving object is a Blender render made by these scripts (`pip install bpy numpy opencv-python OpenEXR`, Python 3.11 or newer).

| Script | Makes |
|---|---|
| `scenes.py PLACE` | a dining place seen by the game's camera: shop, garden, royal, ice, moon |
| `pjel.py`, `plib.py`, `lib.py`, `build.py` | the shared toolbox: materials, fur, desserts, camera, post-processing |

`ART_OUT` is the output folder, `HDRI_DIR` a folder with light maps (`hall.exr`, `night.exr`, `dawn.exr`...; any CC0 HDRI works).
`python3 tools/blender/convert.py` turns finished renders into the files in `assets/img/`. Add a second argument such as `.4` for a quick small preview.
