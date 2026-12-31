---
name: record-voice
description: Record Sir Reginald's spoken lines after adding or changing text in src/lines.js or src/wardrobe.js.
---
1. Write lines he could say in 1 to 4 seconds: dry, pompous, affectionate underneath. No real people or brands.
2. Get the voice model once (about 120 MB, not in git): `kokoro-v1.0.int8.onnx` and `voices-v1.0.bin` from the releases of github.com/thewh1teagle/kokoro-onnx. `pip install kokoro-onnx soundfile scipy numpy`; ffmpeg must be installed.
3. `KOKORO_DIR=/that/folder python3 tools/voice.py` and then `python3 tools/lips.py`. It skips lines that are already recorded; delete an mp3 in `assets/sound/say/` to record it again.
4. Numbers in capitals or odd spellings can be misread: add a spelling to `spoken()` in the tool.
5. Build and commit `src/voice.js`, the new mp3 files and `index.html`.
