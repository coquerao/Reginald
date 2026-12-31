# The 3D artwork

Everything you see that isn't a moving object is a Blender render made by these scripts (`pip install bpy numpy opencv-python OpenEXR`, Python 3.11 or newer).

| Script | Makes |
|---|---|
| `reginald.py MODE` | one face of Reginald without clothes, `hi_MODE.png` (modes: the `M` table in the file) |
| `reginald.py it_NAME` | one piece of clothing over an invisible Reginald, so it fits every face (shapes: `clothes.py`) |
| `scenes.py PLACE` | a dining place seen by the game's camera: shop, garden, royal, ice, moon |
| `pjel.py`, `plib.py`, `lib.py`, `build.py` | the shared toolbox: materials, fur, desserts, camera, post-processing |

`ART_OUT` is the output folder, `HDRI_DIR` a folder with light maps (`hall.exr`, `night.exr`, `dawn.exr`...; any CC0 HDRI works).
`python3 tools/blender/convert.py` turns finished renders into the files in `assets/img/`. Add a second argument such as `.4` for a quick small preview.
