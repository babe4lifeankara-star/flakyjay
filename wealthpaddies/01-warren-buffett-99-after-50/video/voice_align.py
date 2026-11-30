#!/usr/bin/env python3
"""Join the ElevenLabs parts, transcribe with word times (parakeet), align to script.json.
Writes audio/voice.wav, data/words.json (script words with start/end), data/lines.json, and sets shot durations in timeline.json."""
import json, os, re, subprocess, sys, difflib, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 16000
ASR = os.path.expanduser('~/.robbiskill/models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8')
parts = sys.argv[1:]
os.makedirs(f'{H}/audio', exist_ok=True); os.makedirs(f'{H}/data', exist_ok=True)

# 1. join parts with 0.6 s of silence, 44.1k mono wav (master) + 16k copy for ASR
lst = f'{H}/audio/parts.txt'; sil = f'{H}/audio/sil.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', '0.6', sil], check=True)
segs = []
for i, p in enumerate(parts):
    w = f'{H}/audio/part{i+1}.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-ar', '44100', '-ac', '1', w], check=True); segs += [w] + ([sil] if i < len(parts) - 1 else [])
open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'pcm_s16le', f'{H}/audio/voice.wav'], check=True)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{H}/audio/voice.wav', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768; dur = len(x) / SR
print(f'voice {dur:.1f}s')

# 2. chunk at pauses (<= 22 s) and transcribe with token timestamps
hop = SR // 100; n = len(x) // hop; rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1)); quiet = rms < max(.004, .03 * rms.max())
cuts = [0]; f = 0
while f < n:
    lim = cuts[-1] + 2200
    if lim >= n: break
    # best quiet frame between 12 s and 22 s after the last cut
    cand = [k for k in range(cuts[-1] + 1200, lim) if quiet[k] and quiet[max(0, k - 8):k + 8].all()]
    k = cand[-1] if cand else lim
    cuts.append(k); f = k
cuts.append(n)
import sherpa_onnx
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f'{ASR}/encoder.int8.onnx', decoder=f'{ASR}/decoder.int8.onnx', joiner=f'{ASR}/joiner.int8.onnx', tokens=f'{ASR}/tokens.txt', model_type='nemo_transducer', num_threads=4)
heard = []   # (word, start, end)
for a, b in zip(cuts[:-1], cuts[1:]):
    seg = x[a * hop:b * hop]; s = rec.create_stream(); s.accept_waveform(SR, seg); rec.decode_stream(s); r = s.result
    toks, ts = list(r.tokens), list(r.timestamps); t0 = a / 100
    cur = None
    for i, (tk, tt) in enumerate(zip(toks, ts)):
        st = t0 + tt
        if tk.startswith('▁') or tk.startswith(' ') or cur is None:
            if cur: heard.append(cur)
            cur = [tk.replace('▁', '').strip(), st, st + .25]
        else:
            cur[0] += tk; cur[2] = st + .25
    if cur: heard.append(cur)
# end of each word = start of next (capped)
for i in range(len(heard) - 1): heard[i][2] = min(heard[i][2] + .1, heard[i + 1][1]) if heard[i + 1][1] - heard[i][1] < 1.2 else heard[i][1] + .45
print(len(heard), 'words heard')

# 3. align heard words to the script words
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2w(num):
    num = int(num)
    if num < 20: return ONES[num]
    if num < 100: return TENS[num // 10] + ('' if num % 10 == 0 else ' ' + ONES[num % 10])
    return ''
def year(y):   # 1930 -> nineteen thirty, 2025 -> twenty twenty five, 1960s -> nineteen sixties
    s = re.sub(r'\D', '', y); suf = y[len(s):] if y.startswith(s) else ''
    a, b = int(s[:2]), int(s[2:])
    w = n2w(a) + ' ' + (('oh ' + n2w(b)) if 0 < b < 10 else n2w(b) if b else 'hundred')
    if suf == 's': w = w[:-1] + 'ies' if w.endswith('y') else w + 's'
    return w
def norm_tokens(text):
    out = []
    for w in re.findall(r"[A-Za-z0-9']+", text):
        if re.fullmatch(r'(19|20)\d\d s?', w) or re.fullmatch(r'(19|20)\d\ds?', w): out += year(w).split()
        else: out.append(w.lower().replace("'", ''))
    return out
lines = [l['text'] for l in json.load(open(f'{H}/script.json'))['lines']]
sw = []   # (norm word, line idx, display word idx)
disp = []  # display words per line
for li, t in enumerate(lines):
    dw = t.split(); disp.append(dw)
    for di, d in enumerate(dw):
        for nw in norm_tokens(d): sw.append((nw, li, di))
hw = []
for w, a, b in heard:
    for nw in norm_tokens(w) or [w.lower()]: hw.append((nw, a, b))
sm = difflib.SequenceMatcher(None, [w for w, _, _ in sw], [w for w, _, _ in hw], autojunk=False)
tm = [None] * len(sw)
for blk in sm.get_matching_blocks():
    for k in range(blk.size): tm[blk.a + k] = (hw[blk.b + k][1], hw[blk.b + k][2])
# fuzzy fill inside replace opcodes
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op == 'replace' and a2 - a1 and b2 - b1:
        for k in range(a1, a2):
            j = b1 + int((k - a1) * (b2 - b1) / (a2 - a1)); tm[k] = (hw[j][1], hw[j][2])
matched = sum(1 for t in tm if t); print(f'aligned {matched}/{len(sw)} script tokens')
# interpolate gaps
known = [i for i, t in enumerate(tm) if t]
for i in range(len(tm)):
    if tm[i] is None:
        p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
        if p is None: tm[i] = (tm[q][0] - .3, tm[q][0])
        elif q is None: tm[i] = (tm[p][1], tm[p][1] + .3)
        else: f = (i - p) / (q - p); s0 = tm[p][1] + (tm[q][0] - tm[p][1]) * f; tm[i] = (s0, s0 + .25)
# display-word times
words = []
for li, dw in enumerate(disp):
    for di, d in enumerate(dw):
        ks = [k for k, (w, l, dd) in enumerate(sw) if l == li and dd == di]
        if ks: words.append({"w": d, "line": li, "start": round(tm[ks[0]][0], 3), "end": round(tm[ks[-1]][1], 3)})
        else: words.append({"w": d, "line": li, "start": words[-1]["end"] if words else 0, "end": (words[-1]["end"] if words else 0) + .2})
json.dump(words, open(f'{H}/data/words.json', 'w'), indent=0)
L = []
for li in range(len(lines)):
    ws = [w for w in words if w['line'] == li]; L.append({"i": li, "text": lines[li], "start": ws[0]['start'], "end": ws[-1]['end']})
# line boundaries: a line owns the time from its first word (minus a small lead) to the next line's start
for i in range(len(L)): L[i]['cut'] = 0.0 if i == 0 else max(L[i - 1]['end'] - .05, L[i]['start'] - .12)
json.dump({"duration": round(dur, 3), "lines": L}, open(f'{H}/data/lines.json', 'w'), indent=1)

# 4. shot durations
tlp = f'{H}/timeline.json'; tl = json.load(open(tlp)); shots = tl['shots']
starts = [0.0 if i == 0 else L[sh['lines'][0]]['cut'] for i, sh in enumerate(shots)]
for i, sh in enumerate(shots):
    end = starts[i + 1] if i + 1 < len(shots) else dur + 0.8
    sh['duration'] = round(max(0.6, end - starts[i]), 3)
    for c in sh.get('chars', []):
        if c.get('talk'): c['speakAt'] = [0.05, round(sh['duration'] - .08, 3)]
tl['audio'] = 'audio/voice.wav'; json.dump(tl, open(tlp, 'w'), indent=1)
ds = [sh['duration'] for sh in shots]
print(f'{len(shots)} shots, total {sum(ds):.1f}s, median {sorted(ds)[len(ds)//2]:.2f}s, max {max(ds):.2f}s, min {min(ds):.2f}s')
