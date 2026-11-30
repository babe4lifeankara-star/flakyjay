#!/usr/bin/env python3
"""Final pass: burned-in captions (current word highlighted), WP logo watermark, subscribe banners, voice-only audio at -14 LUFS.
  python finish.py renders/silent_or_draft.mp4 renders/out.mp4"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
src, out = sys.argv[1], sys.argv[2]
W, Hh = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(','))
k = W / 1920
words = json.load(open(f'{H}/data/words.json'))
_m = 0.0
for w in words:   # word times must only go forward
    w['start'] = max(w['start'], _m); w['end'] = max(w['end'], w['start'] + .08); _m = w['start'] + .02
L = json.load(open(f'{H}/data/lines.json'))['lines']

# ---- caption chunks: <= 6 words / 34 chars, break at line ends, sentence ends and pauses ----
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    txt = ' '.join(x['w'] for x in cur)
    brk = (nxt is None or nxt['line'] != w['line'] or re.search(r'[.?!:;]["”]?$', w['w']) or len(cur) >= 6 or len(txt) >= 30
           or (nxt and nxt['start'] - w['end'] > .45) or (re.search(r',$', w['w']) and len(cur) >= 3))
    if brk: chunks.append(cur); cur = []
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'
def clean(s): return s.replace('{', '(').replace('}', ')').replace('"', '”' if False else '"')
fs = int(70 * k); ol = max(2, int(6 * k)); mv = int(70 * k)
ass = [f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {Hh}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Display Black,{fs},&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,{ol},{max(1, int(3 * k))},2,{int(80 * k)},{int(80 * k)},{mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""]
for ci, ch in enumerate(chunks):
    end_chunk = chunks[ci + 1][0]['start'] if ci + 1 < len(chunks) else ch[-1]['end'] + .6
    end_chunk = min(end_chunk, ch[-1]['end'] + .7)
    for wi, w in enumerate(ch):
        a = w['start'] if wi else ch[0]['start'] - .05
        b = ch[wi + 1]['start'] if wi + 1 < len(ch) else end_chunk
        if b <= a: b = a + .05
        parts = []
        for j, x in enumerate(ch):
            t = clean(x['w'].upper())
            parts.append('{\\c&H2AC5F5&}' + t + '{\\c&HFFFFFF&}' if j == wi else t)
        ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{' '.join(parts)}")
ev = [a for a in ass[1:]]
import re as _re
def _t(s): h, m, x = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(x)
rows = [(_t(e.split(',')[1]), _t(e.split(',')[2]), e) for e in ev]; rows.sort(key=lambda r: r[0]); fixed = []
for i, (a, b, e) in enumerate(rows):
    nb = min(b, rows[i + 1][0]) if i + 1 < len(rows) else b
    if nb - a < .03: continue
    p_ = e.split(','); p_[2] = ts(nb); fixed.append(','.join(p_))
ass = [ass[0]] + fixed
open(f'{H}/data/captions.ass', 'w').write('\n'.join(ass) + '\n')
print(len(chunks), 'caption chunks')

# ---- subscribe banner windows (seconds) ----
def lstart(i): return L[i]['start']
wins = [(lstart(12), 6.0), (lstart(100), 6.0), (lstart(172), (L[-1]['end'] + .8) - lstart(172))]
total = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
logo = f'{H}/brand/logo.png'; sub = f'{H}/brand/subscribe.png'
lw = int(118 * k); bw = int(540 * k)
inputs = ['-i', src, '-i', f'{H}/audio/voice.wav', '-loop', '1', '-i', logo]
fc = [f"[0:v]ass='{H}/data/captions.ass'[v0]", f"[2:v]scale={lw}:{lw},format=rgba,colorchannelmixer=aa=0.85[lg]",
      f"[v0][lg]overlay=W-w-{int(36*k)}:{int(30*k)}:shortest=1[v1]"]
last = 'v1'
for n, (t0, d) in enumerate(wins):
    inputs += ['-loop', '1', '-t', f'{d:.2f}', '-i', sub]
    idx = 3 + n
    fc.append(f"[{idx}:v]scale={bw}:-1,format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st={max(.5, d - .5):.2f}:d=0.5:alpha=1,setpts=PTS-STARTPTS+{t0:.3f}/TB[s{n}]")
    fc.append(f"[{last}][s{n}]overlay={int(28*k)}:{int(24*k)}:eof_action=pass[v{n+2}]"); last = f'v{n+2}'
_m = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{H}/audio/voice.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
_j = json.loads(_m[_m.rindex('{'):_m.rindex('}') + 1])
fc.append(f"[1:a]loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={_j['input_i']}:measured_TP={_j['input_tp']}:measured_LRA={_j['input_lra']}:measured_thresh={_j['input_thresh']}:offset={_j['target_offset']}:linear=true,aresample=48000[a]")
cmd = ['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-map', '[a]',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', f'{total:.3f}', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
print('done', out)
