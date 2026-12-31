"""Gives every recorded line real lip shapes: the sounds of the words are laid along the recording, 24 times a second.
   KOKORO_DIR=/folder/with/the/model python3 tools/lips.py      (after tools/voice.py)"""
import json, os, re, sys
from kokoro_onnx.tokenizer import Tokenizer
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = SITE + '/src/voice.js'; V = json.loads(open(P).read().split('=', 1)[1].rsplit(';', 1)[0]); K = Tokenizer()
SH = {**dict.fromkeys('ɑaæʌɐ', 'a'), **dict.fromkeys('ɛeəɜɚA', 'e'), **dict.fromkeys('iɪjIY', 'i'), **dict.fromkeys('ɔɒoOQ', 'o'), **dict.fromkeys('uʊwW', 'u'), **dict.fromkeys('lθðɫ', 'l'), **dict.fromkeys('tdnɾ', 'l'), **dict.fromkeys('fv', 'f'), **dict.fromkeys('szʃʒʤʧ', 's'), **dict.fromkeys('mbp', 'm'), **dict.fromkeys('rɹ', 'r'), **dict.fromkeys('kɡghŋx', 'h')}
LEN = {'a': 1.5, 'e': 1.2, 'i': 1.1, 'o': 1.5, 'u': 1.2, 'l': .7, 'f': .8, 's': 1.0, 'm': .8, 'r': .7, 'h': .6}
for t, q in V.items():
    base = q.setdefault('v', q['m']); q['v'] = base                      # keep the loudness track
    clean = re.sub(r'\b[A-Z]{2,}\b', lambda m: m.group(0).capitalize(), t).replace('’', "'").replace('…', ', '); ph = K.phonemize(clean, 'en-gb'); seq = []
    for c in ph:
        if c in SH: seq.append([SH[c], LEN[SH[c]]])
        elif c == 'ː' and seq: seq[-1][1] *= 1.5
        elif c in 'ˈ' and 0: pass
    on = [i for i, c in enumerate(base) if c != '0']
    if not seq or not on: continue
    tot = sum(w for _, w in seq); out = ['0'] * len(base); k = 0; acc = seq[0][1]
    for n, i in enumerate(on):
        at = (n + .5) / len(on) * tot
        while at > acc and k < len(seq) - 1: k += 1; acc += seq[k][1]
        c = seq[k][0]; out[i] = c if not (c in 'ao' and base[i] == '1') else 'e' if c == 'a' else 'u'
    # quick lip closures must not be skipped
    q['m'] = ''.join(out)
for q in V.values(): q.pop('v', None) if '--drop' in sys.argv else None
open(P, 'w').write('// Made by tools/voice.py and tools/lips.py: file, length and lip shapes of every spoken line\nconst VOICE = ' + json.dumps(V, ensure_ascii=False) + ';\n'); print(len(V), 'lines;', V[next(iter(V))])
