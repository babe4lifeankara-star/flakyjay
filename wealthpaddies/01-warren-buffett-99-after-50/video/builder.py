#!/usr/bin/env python3
"""Builds timeline.json for the Warren Buffett video: one diorama per narrated line.
Durations are placeholders; align (voice timings) sets the real ones."""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
LINES = [l['text'] for l in json.load(open(os.path.join(H, 'script.json')))['lines']]

CAST = {
    "warren": {"skin": "#f4c4a0", "suit": "#1f2740", "shirt": "#ffffff", "tie": "#d42a2a", "hair": "buffett", "hair_col": "#f2f2ee", "brow_col": "#f2f2ee", "glasses": "thick"},
    "mid":    {"skin": "#f4c4a0", "suit": "#3a3f4a", "shirt": "#ffffff", "tie": "#d42a2a", "hair": "buffett", "hair_col": "#9a8c7e", "brow_col": "#8a7c6e", "glasses": "thick"},
    "young":  {"skin": "#f4c4a0", "suit": "#3a4a6a", "shirt": "#ffffff", "tie": "#8a2a2a", "hair": "short", "hair_col": "#4a3020", "glasses": "thick"},
    "kid":    {"skin": "#f4c4a0", "suit": "#6a8ab0", "shirt": "#ffffff", "tie": "#c0392b", "hair": "short", "hair_col": "#6a4428"},
    "graham": {"skin": "#ecc19e", "suit": "#5a4a3a", "shirt": "#f4efe2", "bowtie": "#2a4a7a", "tie": "#2a4a7a", "hair": "grey", "hair_col": "#c8c8c8"},
    "housel": {"skin": "#f0c8a8", "suit": "#2f5a7a", "shirt": "#f4efe2", "tie": "#e8b923", "hair": "short", "hair_col": "#5a3a24", "beard": True},
    "owner":  {"skin": "#e8b98f", "suit": "#6a6a72", "shirt": "#f4efe2", "tie": "#2a2a33", "hair": "bald", "hair_col": "#9A9AA4", "moustache": True},
    "banker": {"skin": "#d9a37a", "suit": "#22262e", "shirt": "#f4efe2", "tie": "#e8b923", "hair": "slick", "hair_col": "#1c1b22"},
    "p1":     {"skin": "#c98b62", "dress": "#c0392b", "suit": "#c0392b", "hair": "bob", "hair_col": "#2a1d14"},
    "p2":     {"skin": "#f1c9a0", "suit": "#2f6b55", "shirt": "#f4efe2", "tie": "#e8b923", "hair": "short", "hair_col": "#3a2a1c"},
    "p3":     {"skin": "#8d5a3b", "suit": "#2a7a8a", "dress": "#2a7a8a", "hair": "bun", "hair_col": "#1c1b22"},
    "p4":     {"skin": "#e8b98f", "suit": "#7a4a8a", "shirt": "#f4efe2", "tie": "#f2c230", "hair": "curly", "hair_col": "#7a4a1c"},
}

GREEN, RED, GOLD, WHITE, INK = '#3ddc84', '#ff4d4d', '#ffd24a', '#ffffff', '#18161B'

# ---------------- props (inline svg, centred at 0,0) ----------------
def bottle(lbl='COLA'):
    return (f'<path d="M-14 -120 L14 -120 L14 -90 C40 -60 40 -30 30 0 C40 30 40 90 30 110 L-30 110 C-40 90 -40 30 -30 0 C-40 -30 -40 -60 -14 -90 Z" fill="#5a2a1a" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-14" y="-132" width="28" height="14" fill="#d42a2a" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-36" y="10" width="72" height="44" fill="#d42a2a" stroke="{INK}" stroke-width="5"/><text y="42" text-anchor="middle" font-size="26" class="brush" fill="#fff">{lbl}</text>'
            '<path d="M-20 -70 C-26 -40 -26 -20 -22 0" stroke="#fff" stroke-width="6" opacity=".35" fill="none"/>')
def newspaper(head='OMAHA NEWS'):
    s = f'<rect x="-150" y="-100" width="300" height="200" fill="#f4f0e2" stroke="{INK}" stroke-width="6" transform="rotate(-6)"/><g transform="rotate(-6)"><text x="0" y="-58" text-anchor="middle" font-size="34" class="bold" fill="{INK}">{head}</text>'
    for i in range(5): s += f'<rect x="-128" y="{-30 + i * 24}" width="{150 if i % 2 else 120}" height="10" fill="#bdb6a2"/>'
    s += '<rect x="40" y="-30" width="90" height="100" fill="#cfc8b2" stroke="#18161B" stroke-width="3"/></g>'
    return s
def book(title='THE INTELLIGENT INVESTOR', col='#2a4a7a'):
    words = title.split(' '); mid = len(words) // 2
    l1, l2 = ' '.join(words[:mid]) or title, ' '.join(words[mid:]) if mid else ''
    return (f'<rect x="-120" y="-160" width="240" height="320" rx="8" fill="{col}" stroke="{INK}" stroke-width="7"/><rect x="-120" y="-160" width="30" height="320" fill="#000" opacity=".22"/>'
            f'<rect x="-80" y="-110" width="180" height="4" fill="{GOLD}"/><text x="10" y="-50" text-anchor="middle" font-size="30" class="bold" fill="{GOLD}">{l1}</text>'
            f'<text x="10" y="-10" text-anchor="middle" font-size="30" class="bold" fill="{GOLD}">{l2}</text><rect x="-80" y="100" width="180" height="4" fill="{GOLD}"/>')
def snowball(r=80):
    return (f'<circle r="{r}" fill="#f8fbff" stroke="{INK}" stroke-width="7"/><path d="M{-r*.6:.0f} {r*.3:.0f} A{r} {r} 0 0 0 {r*.7:.0f} {r*.4:.0f}" fill="none" stroke="#b8cde8" stroke-width="{r*.18:.0f}" opacity=".7"/>'
            f'<circle cx="{-r*.3:.0f}" cy="{-r*.35:.0f}" r="{r*.14:.0f}" fill="#fff"/>')
def coin(lbl='$'):
    return f'<circle r="60" fill="#f2c230" stroke="{INK}" stroke-width="7"/><circle r="44" fill="none" stroke="#b8862e" stroke-width="5"/><text y="22" text-anchor="middle" font-size="64" class="brush" fill="#8a5a10">{lbl}</text>'
def candybox():
    return (f'<rect x="-170" y="-90" width="340" height="180" rx="12" fill="#f4efe2" stroke="{INK}" stroke-width="7"/><rect x="-170" y="-90" width="340" height="50" rx="12" fill="#2a2a2a" stroke="{INK}" stroke-width="6"/>'
            f'<text y="-55" text-anchor="middle" font-size="34" class="brush" fill="#fff">CANDIES</text>'
            + ''.join(f'<circle cx="{-120 + i * 60}" cy="{10 + (j * 50)}" r="20" fill="#5a2a1a" stroke="{INK}" stroke-width="4"/>' for i in range(5) for j in range(2)))
def certificate(t1='CITIES SERVICE', t2='3 SHARES'):
    return (f'<rect x="-230" y="-140" width="460" height="280" rx="6" fill="#f6efd6" stroke="{INK}" stroke-width="7"/><rect x="-210" y="-120" width="420" height="240" fill="none" stroke="#3f8a4a" stroke-width="6" stroke-dasharray="14 6"/>'
            f'<text y="-50" text-anchor="middle" font-size="40" class="bold" fill="#2a5a3a">{t1}</text><text y="20" text-anchor="middle" font-size="56" class="brush" fill="#2a5a3a">{t2}</text>'
            f'<circle cx="150" cy="80" r="34" fill="#d42a2a" stroke="{INK}" stroke-width="5"/>')
def letter(stamp='REJECTED'):
    return (f'<rect x="-200" y="-140" width="400" height="280" rx="6" fill="#fbfaf6" stroke="{INK}" stroke-width="6"/>'
            + ''.join(f'<rect x="-170" y="{-100 + i * 32}" width="{300 - (i % 3) * 60}" height="10" fill="#c9c9c4"/>' for i in range(6)))
def bike():
    return (f'<circle cx="-90" cy="40" r="60" fill="none" stroke="{INK}" stroke-width="9"/><circle cx="90" cy="40" r="60" fill="none" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-90 40 L-20 -40 L70 -40 L90 40 M-20 -40 L10 40 L70 -40 M-30 -60 L-2 -60 M70 -40 L60 -80 L90 -84" fill="none" stroke="#c0392b" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>')
def pinball():
    return (f'<rect x="-90" y="-200" width="180" height="120" rx="8" fill="#7a2a8a" stroke="{INK}" stroke-width="6"/><rect x="-70" y="-185" width="140" height="80" fill="#f2c230" stroke="{INK}" stroke-width="4"/>'
            f'<text y="-130" text-anchor="middle" font-size="34" class="brush" fill="#7a2a8a">PINBALL</text><path d="M-100 -80 L100 -80 L120 60 L-120 60 Z" fill="#3a6aa8" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-30" cy="-30" r="14" fill="#ff4d4d" stroke="{INK}" stroke-width="4"/><circle cx="30" cy="0" r="14" fill="#3ddc84" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-110" y="60" width="16" height="120" fill="{INK}"/><rect x="94" y="60" width="16" height="120" fill="{INK}"/>')
def golfballs():
    return ''.join(f'<circle cx="{x}" cy="{y}" r="26" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="{x-6}" cy="{y-6}" r="3" fill="#bbb"/><circle cx="{x+7}" cy="{y+2}" r="3" fill="#bbb"/>' for x, y in [(-50, 20), (0, 20), (50, 20), (-25, -22), (25, -22)])
def train():
    s = f'<rect x="-300" y="-80" width="200" height="120" rx="10" fill="#2a2a33" stroke="{INK}" stroke-width="6"/><rect x="-260" y="-140" width="70" height="70" fill="#2a2a33" stroke="{INK}" stroke-width="6"/><rect x="-170" y="-60" width="50" height="40" fill="#f6c65a" stroke="{INK}" stroke-width="4"/>'
    for k in range(2): s += f'<rect x="{-80 + k * 200}" y="-60" width="180" height="100" rx="8" fill="{"#c0392b" if k else "#2a6a8a"}" stroke="{INK}" stroke-width="6"/>'
    for x in (-260, -150, -40, 40, 160, 240): s += f'<circle cx="{x}" cy="50" r="26" fill="#444" stroke="{INK}" stroke-width="5"/>'
    return s
def factory_icon():
    return f'<path d="M-140 80 L-140 -20 L-80 -60 L-80 -20 L-20 -60 L-20 -20 L40 -60 L40 -120 L80 -120 L80 80 Z" fill="#9a4a36" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><rect x="-110" y="10" width="40" height="40" fill="#f6c65a" stroke="{INK}" stroke-width="4"/><rect x="-40" y="10" width="40" height="40" fill="#f6c65a" stroke="{INK}" stroke-width="4"/>'
def shield():
    return f'<path d="M0 -110 L90 -80 L80 30 C70 80 30 100 0 120 C-30 100 -70 80 -80 30 L-90 -80 Z" fill="#2a6aa8" stroke="{INK}" stroke-width="7"/><path d="M-36 0 L-8 30 L40 -30" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
def bolt():
    return f'<path d="M20 -120 L-60 20 L0 20 L-20 120 L70 -30 L10 -30 Z" fill="{GOLD}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
def apple():
    return f'<path d="M0 -60 C-50 -100 -120 -60 -110 10 C-100 80 -50 120 0 100 C50 120 100 80 110 10 C120 -60 50 -100 0 -60 Z" fill="#c0392b" stroke="{INK}" stroke-width="7"/><path d="M0 -60 C0 -90 10 -110 30 -120" fill="none" stroke="{INK}" stroke-width="7"/><path d="M10 -90 C30 -120 70 -110 70 -100 C50 -80 20 -80 10 -90 Z" fill="#3f8a4a" stroke="{INK}" stroke-width="5"/>'
def box(lbl='BERKSHIRE'):
    return (f'<path d="M-200 -60 L200 -60 L200 160 L-200 160 Z" fill="#c9965a" stroke="{INK}" stroke-width="7"/><path d="M-200 -60 L-150 -130 L250 -130 L200 -60 Z" fill="#dfb070" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M200 -60 L250 -130 L250 90 L200 160 Z" fill="#a8783e" stroke="{INK}" stroke-width="7"/><text y="60" text-anchor="middle" font-size="52" class="brush" fill="{INK}">{lbl}</text>')
def house_icon():
    return f'<rect x="-110" y="-30" width="220" height="140" fill="#ead9b8" stroke="{INK}" stroke-width="6"/><path d="M-140 -20 L0 -130 L140 -20 Z" fill="#7a3a2c" stroke="{INK}" stroke-width="6"/><rect x="-25" y="40" width="50" height="70" fill="#6a4a30" stroke="{INK}" stroke-width="5"/>'
def breakfast():
    return (f'<rect x="-120" y="-30" width="140" height="110" rx="8" fill="#f4efe2" stroke="{INK}" stroke-width="6"/><path d="M-100 -30 C-100 -70 0 -70 0 -30 Z" fill="#e8a23a" stroke="{INK}" stroke-width="5"/><rect x="-104" y="-6" width="108" height="16" fill="#8a4a2a"/>'
            f'<path d="M50 -70 L130 -70 L120 80 L60 80 Z" fill="#fff" stroke="{INK}" stroke-width="6"/><rect x="50" y="-90" width="80" height="22" rx="4" fill="#c0392b" stroke="{INK}" stroke-width="5"/>'
            f'<text x="-50" y="60" text-anchor="middle" font-size="30" class="brush" fill="{INK}">$3</text>')
def basket():
    return f'<path d="M-110 -20 L110 -20 L90 90 L-90 90 Z" fill="#c9965a" stroke="{INK}" stroke-width="7"/><path d="M-80 -20 C-80 -110 80 -110 80 -20" fill="none" stroke="{INK}" stroke-width="9"/>' + ''.join(f'<line x1="{x}" y1="-10" x2="{x*0.85:.0f}" y2="85" stroke="{INK}" stroke-width="4"/>' for x in (-60, -20, 20, 60))
def tree(scale=1, leaves='#3f8a4a'):
    return f'<g transform="scale({scale})"><rect x="-22" y="-40" width="44" height="160" fill="#7a5a3a" stroke="{INK}" stroke-width="6"/><circle cy="-120" r="120" fill="{leaves}" stroke="{INK}" stroke-width="7"/><circle cx="-80" cy="-70" r="70" fill="{leaves}" stroke="{INK}" stroke-width="6"/><circle cx="80" cy="-70" r="70" fill="{leaves}" stroke="{INK}" stroke-width="6"/></g>'
def sapling():
    return f'<rect x="-6" y="-80" width="12" height="80" fill="#7a5a3a" stroke="{INK}" stroke-width="4"/><path d="M0 -70 C-40 -100 -60 -80 -50 -60 C-30 -50 -10 -60 0 -70 Z M0 -80 C40 -110 60 -90 50 -70 C30 -60 10 -70 0 -80 Z" fill="#5aa85a" stroke="{INK}" stroke-width="4"/><ellipse cy="4" rx="70" ry="16" fill="#6a4a30" stroke="{INK}" stroke-width="5"/>'
def piggy():
    return (f'<ellipse rx="130" ry="95" fill="#f2a0b0" stroke="{INK}" stroke-width="7"/><circle cx="110" cy="-10" r="40" fill="#f2a0b0" stroke="{INK}" stroke-width="6"/><ellipse cx="135" cy="-5" rx="18" ry="14" fill="#e07a90" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="95" cy="-30" r="7" fill="{INK}"/><rect x="-30" y="-100" width="60" height="12" rx="5" fill="{INK}"/><rect x="-90" y="70" width="30" height="50" fill="#f2a0b0" stroke="{INK}" stroke-width="5"/><rect x="60" y="70" width="30" height="50" fill="#f2a0b0" stroke="{INK}" stroke-width="5"/>')
def hourglass():
    return f'<rect x="-90" y="-150" width="180" height="20" fill="#7a5a3a" stroke="{INK}" stroke-width="6"/><rect x="-90" y="130" width="180" height="20" fill="#7a5a3a" stroke="{INK}" stroke-width="6"/><path d="M-70 -130 L70 -130 L10 0 L70 130 L-70 130 L-10 0 Z" fill="#e1f0ff" fill-opacity=".5" stroke="{INK}" stroke-width="6"/><path d="M-40 -80 L40 -80 L5 -5 L-5 -5 Z M-55 125 L55 125 L0 60 Z" fill="{GOLD}"/>'
def moneybag(lbl='$'):
    return f'<path d="M-40 -110 L40 -110 L25 -70 C110 -30 120 110 0 120 C-120 110 -110 -30 -25 -70 Z" fill="#c9a86a" stroke="{INK}" stroke-width="7"/><path d="M-40 -80 L40 -80" stroke="{INK}" stroke-width="8"/><text y="60" text-anchor="middle" font-size="90" class="brush" fill="#3f6a2a">{lbl}</text>'
def bank():
    return f'<rect x="-200" y="-40" width="400" height="200" fill="#ede6d4" stroke="{INK}" stroke-width="7"/><path d="M-230 -40 L0 -160 L230 -40 Z" fill="#e2dac4" stroke="{INK}" stroke-width="7"/>' + ''.join(f'<rect x="{x}" y="-20" width="34" height="160" fill="#f8f3e4" stroke="{INK}" stroke-width="5"/>' for x in (-170, -90, -10, 70, 140)) + f'<text y="-75" text-anchor="middle" font-size="36" class="bold" fill="{INK}">BANK</text>'

# ---------------- builders ----------------
def P(svg, x, y, s=1, start=0.2, inn='pop', loop=None, kf=None, rot=0, hud=True, z=None, end=None):
    l = {"kind": "svg", "svg": svg, "x": x, "y": y, "s": s, "start": start, "in": inn, "hud": hud}
    if loop: l["loop"] = loop
    if kf: l["kf"] = kf
    if rot: l["rot"] = rot
    if z: l["z"] = z
    if end is not None: l["end"] = end; l["out"] = "fade"
    return l
def T(text, x, y, size=96, color=WHITE, font='brush', start=0.3, inn='pop', stroke=INK, sw=10, glow=None, box=None, hud=True, rot=0, end=None, align=None):
    l = {"kind": "text", "text": text, "x": x, "y": y, "size": size, "font": font, "color": color, "stroke": stroke, "sw": sw, "start": start, "in": inn, "hud": hud}
    if glow: l["glow"] = glow
    if box: l["box"] = box
    if rot: l["rot"] = rot
    if align: l["align"] = align
    if end is not None: l["end"] = end; l["out"] = "fade"
    return l
def C(to, x, y, fmt='plain', size=180, color=GREEN, frm=0, dur=1.4, start=0.3, dec=None, cur=True, plus=False, unit=None):
    c = {"from": frm, "to": to, "fmt": fmt, "dur": dur, "cur": cur, "plus": plus}
    if dec is not None: c["dec"] = dec
    if unit: c["unit"] = unit
    return {"kind": "text", "text": "", "counter": c, "x": x, "y": y, "size": size, "font": "brush", "color": color, "glow": 16, "stroke": INK, "sw": 10, "start": start, "in": "pop", "hud": True}
def STAMP(text, x, y, size=84, color='#d9322e', start=1.0, rot=-8):
    return {"kind": "stamp", "text": text, "x": x, "y": y, "size": size, "color": color, "start": start, "in": "stamp", "rot": rot, "hud": True}
def TAG(text, start=0.2):
    return {"kind": "text", "text": text, "x": 70, "y": 120, "size": 46, "font": "bold", "color": INK, "stroke": None, "sw": 0, "align": "left", "box": {"fill": GOLD, "stroke": INK, "pad": 18}, "start": start, "in": "slideL", "hud": True}
def CAL(steps, x=1500, y=330, circle=None):
    l = {"kind": "calendar", "x": x, "y": y, "steps": [{"at": a, "m": m, "d": d} for a, m, d in steps], "in": "pop", "hud": True}
    if circle is not None: l["circleAt"] = circle
    return l
def ARROW(pts, x, y, color=GREEN, at=0.4, dur=1.0, sw=14, head='arrow', dash=None):
    l = {"kind": "poly", "pts": pts, "x": x, "y": y, "stroke": color, "sw": sw, "draw": {"at": at, "dur": dur}, "head": head, "hud": True}
    if dash: l["dash"] = dash
    return l
def DOC(rows, x=1250, y=470, w=760, header=None, size=40, start=0.2):
    l = {"kind": "doc", "x": x, "y": y, "w": w, "rows": rows, "size": size, "start": start, "in": "pop", "hud": True}
    if header: l["header"] = header
    return l
def CASH(x, y, rows=2, s=0.8, start=0.6):
    return {"kind": "cash", "x": x, "y": y, "rows": rows, "s": s, "in": "drop", "start": start, "hud": True}
def ch(p, x, y=980, s=1.0, mood='neutral', pose='idle', face=0, talk=False, **kw):
    d = {"puppet": p, "x": x, "y": y, "s": round(s * 1.3, 3), "mood": mood, "pose": pose, "face": face}
    if talk: d["talk"] = True
    d.update(kw); return d
def cam(z0=1.0, z1=1.15, x0=960, y0=540, x1=None, y1=None, d=4.5):
    return [{"t": 0, "x": x0, "y": y0, "z": z0}, {"t": d, "x": x1 if x1 is not None else x0, "y": y1 if y1 is not None else y0, "z": z1}]

SHOTS = []
def S(lines, set=None, chars=None, layers=None, cmv=None, **kw):
    lines = [lines, lines] if isinstance(lines, int) else list(lines)
    sh = {"id": f"l{lines[0]:03d}", "lines": lines, "duration": 4.0, "cam": cmv or cam()}
    if set: sh["set"] = set
    if chars: sh["chars"] = chars
    if layers: sh["layers"] = layers
    sh.update(kw); SHOTS.append(sh)
def CARD(line, text, **kw):
    SHOTS.append(dict({"id": f"c{line:03d}", "lines": [line, line], "duration": 3.0, "type": "card", "text": text, "tin": "flash"}, **kw))
def NUM(line, items, objects=None, paper='#e9e2d0', **kw):
    SHOTS.append(dict({"id": f"n{line:03d}", "lines": [line, line], "duration": 3.0, "type": "numbers", "paper": paper, "items": items, "objects": objects or []}, **kw))
def NI(text, x, y, size=200, color=RED, start=0.3, counter=None, font='brush', glow=None):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "start": start, "font": font}
    if counter: d["counter"] = counter
    if glow is not None: d["glow"] = glow
    return d

OFF = {"kind": "office", "time": "night", "calendar": "MAY 1965"}

# ===================== CHAPTER 1: HOOK (0-10) =====================
S(0, {"kind": "city", "time": "night", "landmark": "skyscraper"}, [ch("warren", 640, 990, 1.25, 'happy', 'wave', .3, enter='left')],
  [T("WARREN BUFFETT", 1280, 300, 110, GOLD, start=.6), T("THE ORACLE OF OMAHA", 1280, 400, 54, WHITE, font='hand', start=1.2, inn='slideR')], cam(1.0, 1.2, 960, 540, 900, 580), fx=["bokeh"])
S(1, {"kind": "vault"}, [ch("warren", 520, 1000, 1.05, 'smug', 'present', .4)],
  [C(100, 1260, 420, 'B', 230, GREEN, dur=1.6, unit='+'), T("EVEN AFTER GIVING BILLIONS AWAY", 1260, 560, 54, WHITE, font='hand', start=1.8, inn='slideR'), CASH(1260, 860, 3, .9, .9)], cam(1.0, 1.18), fx=["bills"])
S(2, None, None, [], type='card', text="But here's the part almost nobody talks about...")
SHOTS[-1].update(id="c002", tin="flash")
S(3, {"kind": "office", "time": "night", "calendar": "AGE 50"}, [ch("warren", 640, 990, 1.2, 'think', 'think', .4)],
  [P(hourglass(), 1300, 450, 1.3, .2, 'drop', 'swing'), T("HIS WHOLE LIFE", 1300, 180, 72, GOLD, start=.6)], cam(1.0, 1.15, 960, 540, 1000, 560))
NUM(4, [NI("99%", 960, 520, 360, GREEN, .2, glow=22), NI("CAME AFTER AGE 50", 960, 760, 110, INK, 1.0, font='hand', glow=0)], [{"kind": "cash", "x": 360, "y": 980, "rows": 3, "s": .9}, {"kind": "cash", "x": 1560, "y": 980, "rows": 3, "s": .9}])
S(5, {"kind": "park", "time": "day"}, [ch("p2", 480, 990, .95, 'happy', 'wave', .3), ch("p1", 760, 990, .9, 'happy', 'idle', -.2), ch("warren", 1400, 990, 1.05, 'grin', 'gesture', -.3)],
  [T("MOST OF IT AFTER 65", 960, 200, 96, GOLD), T("RETIREMENT AGE", 620, 380, 50, WHITE, font='hand', start=1.2, box={"fill": "#2f6b55", "stroke": INK})], cam(1.0, 1.12))
S(6, {"kind": "street", "time": "dusk", "sign": "PHARMACY"}, [ch("p4", 520, 990, .95, 'sleep', 'idle', .2), ch("warren", 1300, 990, 1.1, 'grin', 'cheer', -.3)],
  [T("BILLIONAIRE... AT 60+?", 960, 220, 100, GOLD), P(moneybag('$'), 1600, 620, .9, .9, 'drop')], cam(1.0, 1.15, 960, 540, 1100, 560))
S(7, {"kind": "trading", "mood": "green"}, [ch("warren", 560, 1020, 1.05, 'neutral', 'shrug', .3)],
  [STAMP("NOT A STOCK TIP", 1250, 380, 76, start=.3), STAMP("NOT LUCK", 1250, 600, 90, start=1.6, rot=6)], cam(1.0, 1.15))
S(8, {"kind": "street", "time": "day", "sign": "MAIN ST"}, [ch("p1", 380, 990, .85, 'happy', 'wave', .3), ch("p2", 700, 990, .9, 'happy', 'idle', .1), ch("p3", 1220, 990, .85, 'happy', 'clap', -.1), ch("p4", 1540, 990, .9, 'grin', 'cheer', -.3)],
  [T("EVERYONE HAS IT", 960, 220, 104, GOLD), P(hourglass(), 960, 520, .9, 1.0, 'pop', 'bob')], cam(1.0, 1.1))
S([9, 10], {"kind": "stage", "spotX": 1300}, [ch("warren", 1300, 990, 1.15, 'happy', 'present', -.4)],
  [T("BY THE END OF THIS VIDEO...", 640, 300, 72, WHITE, font='hand'), T("HOW IT WORKS", 640, 450, 90, GOLD, start=1.6), T("+ HOW TO USE IT", 640, 580, 72, GREEN, start=2.6)], cam(1.0, 1.15, 960, 540, 1100, 560))

# ===================== CHAPTER 2: THE KID (11-26) =====================
CARD(11, "Chapter 1: The Kid Who Loved Money")
S(12, {"kind": "street", "time": "dusk", "sign": "BREAD LINE"}, [ch("p2", 520, 990, .9, 'sad', 'idle', .2), ch("p4", 760, 990, .85, 'worry', 'idle', .2), ch("kid", 1300, 990, .8, 'grin', 'cheer', -.3)],
  [T("THE GREAT DEPRESSION", 960, 200, 90, '#ff9a6a'), T("MONEY WAS TIGHT", 960, 300, 56, WHITE, font='hand', start=1.0), P(coin(), 1520, 520, .8, 1.4, 'drop', 'spin')], cam(1.0, 1.12), bgFilter="saturate(.6)")
S(13, {"kind": "grocery", "sign": "BUFFETT &amp; SON"}, [ch("kid", 760, 990, .8, 'happy', 'hold', .3)],
  [P(bottle(), 760, 720, .7, .3, 'pop', 'bob', hud=False), P(bottle(), 1100, 640, 1.0, .9, 'drop'), P(bottle(), 1250, 640, 1.0, 1.1, 'drop'), P(bottle(), 1400, 640, 1.0, 1.3, 'drop'), TAG("OMAHA, 1936")], cam(1.0, 1.15))
S(14, {"kind": "house", "time": "day"}, [ch("kid", 640, 990, .8, 'grin', 'hold', .3), ch("p3", 1280, 990, .9, 'happy', 'wave', -.3)],
  [P(bottle(), 700, 760, .6, .2, 'pop', hud=False), T("SOLD ONE BY ONE", 1000, 420, 90, GOLD, start=.6), T("+ A SMALL PROFIT EACH", 1000, 540, 64, GREEN, start=1.6)], cam(1.0, 1.12))
S(15, {"kind": "street", "time": "day", "sign": "NEWSSTAND"}, [ch("kid", 400, 990, .85, 'happy', 'walk', .5, path=[{"t": 0, "x": 300, "y": 990}, {"t": 4, "x": 1100, "y": 990, "ease": "lin"}])],
  [P(newspaper(), 1450, 450, 1.0, .3, 'drop', 'swing'), T("THOUSANDS OF PAPERS", 1450, 760, 70, GOLD, start=1.0), TAG("TEENAGER")], cam(1.0, 1.1))
S(16, {"kind": "street", "time": "dusk", "sign": "BARBER"}, [ch("young", 520, 990, .9, 'smug', 'present', .3)],
  [P(pinball(), 1050, 720, 1.0, .3, 'drop', hud=False), P(golfballs(), 1500, 680, 1.2, 1.0, 'drop'), T("SPLIT 50/50", 1050, 220, 90, GOLD, start=1.4)], cam(1.0, 1.15))
S(17, {"kind": "office", "time": "night", "calendar": "APR 1944"}, [ch("kid", 560, 990, .85, 'think', 'type', .4)],
  [DOC([{"text": "TAX RETURN, 1944", "hl": True}, {"text": "Name: Warren Buffett"}, {"text": "Age: 13", "circle": True}, {"gray": True, "w": .7}], 1250, 480, 720, "IRS FORM 1040")], cam(1.0, 1.15))
S(18, {"kind": "office", "time": "night", "calendar": "APR 1944"}, [ch("kid", 520, 990, .85, 'smug', 'point', .4)],
  [P(bike(), 1250, 560, 1.4, .3, 'pop'), STAMP("BUSINESS EXPENSE", 1250, 300, 64, '#2a7a38', 1.2, 4), T("HIS BICYCLE", 1250, 800, 70, WHITE, font='hand', start=1.8)], cam(1.0, 1.15))
S(19, {"kind": "trading", "mood": "green"}, [ch("kid", 560, 1020, .8, 'grin', 'cheer', .3)],
  [TAG("AGE 11, 1942"), T("HIS FIRST STOCK", 1250, 220, 96, GOLD, start=.5)], cam(1.0, 1.15))
S(20, None, None, [P(certificate(), 960, 420, 1.4, .2, 'drop')], type='numbers', paper='#e9e2d0', objects=[], items=[NI("$38 EACH", 960, 820, 150, '#2a7a38', 1.2, glow=6)])
SHOTS[-1]["id"] = "n020"
S(21, {"kind": "trading", "mood": "red"}, [ch("kid", 520, 1020, .8, 'panic', 'panic', .3)],
  [C(27, 1250, 450, 'plain', 240, RED, frm=38, dur=1.2), ARROW([[0, 0], [160, 120], [260, 90], [420, 300]], 1050, 560, RED, .3, 1.2, head='dot')], cam(1.0, 1.2), shake=[{"at": 1.5, "dur": .4, "amp": 8}])
S(22, {"kind": "trading", "mood": "green"}, [ch("kid", 520, 1020, .8, 'happy', 'clap', .3)],
  [C(40, 1250, 420, 'plain', 240, GREEN, frm=27, dur=1.2), STAMP("SOLD!", 1250, 680, 110, '#2a7a38', 1.6, 6), T("TINY PROFIT", 1250, 820, 56, WHITE, font='hand', start=2.2)], cam(1.0, 1.15))
S(23, {"kind": "trading", "mood": "green"}, [ch("kid", 460, 1020, .8, 'shock', 'facepalm', .3)],
  [C(200, 1250, 380, 'plain', 260, GREEN, frm=40, dur=2.2), ARROW([[0, 300], [200, 240], [350, 160], [500, 0]], 1000, 300, GREEN, .3, 2.0)], cam(1.0, 1.2))
S(24, {"kind": "library"}, [ch("kid", 1380, 1000, .85, 'think', 'think', .3)], [T("LESSON #1", 650, 300, 110, GOLD, start=.3)], cam(1.0, 1.15))
S(25, None, None, None, type='card', text="The money isn't made in the buying or the selling.")
SHOTS[-1].update(id="c025")
S(26, {"kind": "park", "time": "day"}, [ch("kid", 560, 990, .8, 'happy', 'idle', .3)],
  [P(sapling(), 1100, 900, 1.3, .2, 'grow', hud=False), T("IT'S MADE IN THE WAITING", 1200, 260, 92, GOLD, start=.6), P(hourglass(), 1500, 600, .8, 1.2, 'pop', 'swing')], cam(1.0, 1.15))

# ===================== CHAPTER 3: TEACHER (27-49) =====================
S(27, {"kind": "living"}, [ch("young", 640, 1010, .95, 'smug', 'hold', .3)],
  [P(piggy(), 1300, 620, 1.0, .3, 'drop', 'bob'), C(5000, 1300, 340, 'plain', 140, GREEN, dur=1.6, unit='+')], cam(1.0, 1.15))
S(28, {"kind": "street", "time": "day", "sign": "SCHOOL"}, [ch("p2", 520, 990, .85, 'shock', 'idle', .3), ch("young", 1250, 990, .95, 'smug', 'pocket', -.3)],
  [T("A FORTUNE FOR A TEENAGER", 960, 220, 90, GOLD), CASH(1600, 860, 2, .7, .9)], cam(1.0, 1.12))
S(29, {"kind": "farm"}, [ch("young", 560, 990, .95, 'happy', 'present', .3)], [T("HE BOUGHT A FARM", 1100, 220, 100, GOLD), TAG("AGE 14")], cam(1.0, 1.15))
S(30, {"kind": "capitol", "time": "day"}, [ch("young", 560, 1020, .95, 'sad', 'idle', .3)],
  [T("HARVARD BUSINESS SCHOOL", 960, 150, 72, '#a51c30', stroke=WHITE, sw=8), P(letter(), 1300, 560, 1.0, .5, 'slideR'), STAMP("REJECTED", 1300, 560, 92, start=1.6)], cam(1.0, 1.15))
S(31, {"kind": "street", "time": "dusk", "sign": "BUS STOP"}, [ch("young", 760, 990, .95, 'think', 'pocket', .2)],
  [T("BEST THING THAT EVER HAPPENED", 960, 220, 80, GOLD, start=.8)], cam(1.0, 1.15, 960, 540, 800, 580))
S(32, {"kind": "library"}, [ch("young", 1400, 1010, .95, 'shock', 'hold', -.4)],
  [P(book(), 760, 460, 1.4, .3, 'pop', 'float'), T("BENJAMIN GRAHAM", 760, 820, 64, WHITE, font='hand', start=1.2), TAG("AGE 19")], cam(1.0, 1.15))
S(33, {"kind": "library"}, [ch("young", 1100, 1010, 1.1, 'grin', 'cheer', -.2)], [P(book(), 600, 480, 1.0, .1, 'pop', 'float'), T("LIFE: CHANGED", 600, 820, 80, GOLD, start=.8)], cam(1.15, 1.3, 960, 540, 1000, 520))
S(34, {"kind": "capitol", "time": "day"}, [ch("young", 520, 1020, .9, 'happy', 'walk', .5, path=[{"t": 0, "x": 300, "y": 1020}, {"t": 3.5, "x": 760, "y": 1020}]), ch("graham", 1400, 1020, .95, 'happy', 'wave', -.4)],
  [T("COLUMBIA UNIVERSITY", 960, 140, 72, '#1d4f91', stroke=WHITE, sw=8), TAG("NEW YORK, 1950")], cam(1.0, 1.12))
S(35, {"kind": "stage", "spotX": 600, "screen": "#1f3a2a"}, [ch("graham", 600, 990, 1.05, 'think', 'present', .4)],
  [T("A SHARE IS NOT A", 1200, 330, 64, WHITE, font='hand'), T("LOTTERY TICKET", 1200, 450, 96, GOLD, start=.8), STAMP("NO", 1500, 600, 90, start=1.8)], cam(1.0, 1.12))
S(36, {"kind": "stage", "spotX": 600, "screen": "#1f3a2a"}, [ch("graham", 600, 990, 1.05, 'happy', 'point', .4)],
  [P(factory_icon(), 1250, 480, 1.6, .2, 'pop'), T("A PIECE OF A REAL BUSINESS", 1250, 760, 64, GOLD, start=.8)], cam(1.0, 1.12, 960, 540, 1000, 540))
S(37, {"kind": "office", "time": "night", "calendar": "1951"}, [ch("young", 520, 990, .95, 'think', 'type', .3)],
  [DOC([{"text": "Business: ACME Co."}, {"text": "Profits: steady"}, {"text": "TRUE VALUE: $100", "hl": True}], 1250, 460, 700, "VALUATION NOTES")], cam(1.0, 1.15))
S(38, {"kind": "office", "time": "night", "calendar": "1951"}, [ch("young", 520, 990, .95, 'smug', 'point', .3)],
  [T("VALUE: $100", 1250, 330, 90, GREEN), T("PRICE: $60", 1250, 460, 90, GOLD, start=.9), STAMP("BUY", 1250, 650, 110, '#2a7a38', 1.8, 6)], cam(1.0, 1.15))
CARD(39, "Price is what you pay.")
CARD(40, "Value is what you get.", tin=None)
S(41, {"kind": "office", "time": "day", "calendar": "1951"}, [ch("young", 640, 990, .95, 'happy', 'gesture', .4), ch("graham", 1320, 990, .95, 'neutral', 'pocket', -.4)],
  [T("PLEASE HIRE ME!", 640, 300, 72, GOLD)], cam(1.0, 1.12))
S(42, {"kind": "office", "time": "day", "calendar": "1951"}, [ch("young", 640, 990, .95, 'worry', 'shrug', .4), ch("graham", 1320, 990, .95, 'angry', 'hip', -.4)],
  [T("I'LL WORK FOR FREE", 640, 300, 64, WHITE, font='hand'), STAMP("NO", 1320, 330, 110, start=1.4)], cam(1.0, 1.15, 960, 540, 1100, 560))
S(43, {"kind": "map", "cities": [[420, 330], [560, 290]]}, None,
  [{"kind": "pin", "x": 420, "y": 330, "text": "OMAHA", "start": .2, "hud": True}, {"kind": "pin", "x": 560, "y": 290, "text": "NEW YORK", "start": .9, "hud": True},
   ARROW([[0, 0], [70, -60], [140, -40]], 420, 330, GOLD, 1.3, 1.0, 8, 'arrow', '14 10'), T("KEPT INVESTING. KEPT ASKING.", 1250, 760, 70, GOLD, start=1.6)], cam(1.6, 1.8, 500, 330, 520, 330))
S(44, {"kind": "office", "time": "day", "calendar": "1954"}, [ch("young", 640, 990, .95, 'laugh', 'cheer', .4), ch("graham", 1320, 990, .95, 'happy', 'present', -.4)],
  [STAMP("HIRED!", 960, 300, 110, '#2a7a38', .8, 4), TAG("NEW YORK, 1954")], cam(1.0, 1.12))
S(45, {"kind": "library"}, [ch("young", 1380, 1010, .95, 'smug', 'think', -.3)], [T("SMALL DETAIL.", 650, 330, 90, WHITE), T("SAYS EVERYTHING.", 650, 460, 96, GOLD, start=1.0)], cam(1.0, 1.15))
S([46, 47], {"kind": "hill", "time": "day"}, [ch("young", 520, 900, .85, 'angry', 'push', .4, path=[{"t": 0, "x": 420, "y": 960}, {"t": 4, "x": 900, "y": 820}])],
  [T("HE DIDN'T GIVE UP", 1250, 220, 90, GOLD), T("HE KEPT AT IT.", 1250, 340, 70, WHITE, font='hand', start=2.0)], cam(1.0, 1.15))
S(48, {"kind": "office", "time": "night", "calendar": "1956"}, [ch("young", 640, 990, .95, 'happy', 'hold', .3)],
  [T("✓ THE SYSTEM", 1250, 330, 90, GREEN, start=.3), T("✓ THE TEACHER", 1250, 470, 90, GREEN, start=1.1)], cam(1.0, 1.15))
S(49, {"kind": "office", "time": "night", "calendar": "1956"}, [ch("young", 640, 990, .95, 'think', 'idle', .3)], [P(hourglass(), 1250, 480, 1.4, .2, 'drop', 'swing'), T("NOW HE NEEDED TIME", 1250, 800, 72, GOLD, start=.6)], cam(1.15, 1.3, 960, 540, 1000, 520))

# ===================== CHAPTER 4: SLOW AND STEADY (50-79) =====================
CARD(50, "Chapter 2: Slow and Steady")
S(51, {"kind": "living", "screen": "#2a5a3a"}, [ch("young", 420, 1010, .9, 'happy', 'present', .4), ch("p1", 900, 1010, .8, 'happy', 'idle', -.2), ch("p2", 1150, 1010, .82, 'happy', 'idle', -.2), ch("p4", 1450, 1010, .8, 'grin', 'clap', -.3)],
  [T("BUFFETT PARTNERSHIP, 1956", 960, 300, 76, GOLD), CASH(960, 520, 2, .7, .9)], cam(1.0, 1.12))
S(52, None, None, None, type='chart', chart={"title": "Year after year", "bars": [{"value": .35, "text": "MARKET", "label": "1957", "color": "red"}, {"value": .55, "text": "BUFFETT", "label": "1957"}, {"value": .4, "text": "MARKET", "label": "1960", "color": "red"}, {"value": .8, "text": "BUFFETT", "label": "1960"}]})
SHOTS[-1]["id"] = "ch052"
S(53, {"kind": "vault"}, [ch("young", 560, 1010, 1.0, 'grin', 'cheer', .3)], [C(1, 1270, 420, 'M', 240, GREEN, dur=1.4, dec=0), T("MILLIONAIRE AT ~30", 1270, 600, 70, GOLD, start=1.4)], cam(1.0, 1.15), fx=["confetti"])
S(54, {"kind": "factory", "time": "dusk"}, [ch("mid", 1450, 1000, .9, 'smug', 'pocket', -.3)], [TAG("1962: A STRUGGLING TEXTILE MILL")], cam(1.0, 1.12, 960, 540, 900, 520))
S(55, {"kind": "boardroom"}, [ch("owner", 600, 1010, .95, 'happy', 'present', .4), ch("mid", 1320, 1010, .95, 'happy', 'idle', -.4)],
  [T("DEAL: $11.50 A SHARE", 960, 820, 76, GREEN, start=.6)], cam(1.0, 1.12))
S(56, {"kind": "boardroom"}, [ch("owner", 600, 1010, .95, 'smug', 'hip', .4), ch("mid", 1320, 1010, .95, 'shock', 'idle', -.4)],
  [DOC([{"text": "OFFER: $11.375", "circle": True}], 960, 380, 560, "THE LETTER", 52)], cam(1.0, 1.15, 960, 540, 1000, 500))
S(57, {"kind": "factory", "time": "red"}, [ch("mid", 640, 1000, 1.0, 'angry', 'point', .3), ch("owner", 1300, 1000, .95, 'shock', 'panic', -.3, path=[{"t": 1.5, "x": 1300, "y": 1000}, {"t": 3.5, "x": 2200, "y": 1000}])],
  [STAMP("BOUGHT THE COMPANY", 960, 260, 70, start=.4), STAMP("FIRED!", 1300, 450, 96, start=1.4, rot=8)], cam(1.0, 1.15), shake=[{"at": 1.4, "dur": .4, "amp": 10}])
S(58, {"kind": "factory", "time": "night"}, [ch("warren", 600, 1000, 1.0, 'sad', 'facepalm', .3)], [T("\"THE DUMBEST STOCK I EVER BOUGHT\"", 1100, 220, 64, WHITE, font='hand')], cam(1.0, 1.15))
S(59, {"kind": "factory", "time": "red"}, None, [T("TEXTILES: DYING", 960, 220, 100, RED), {"kind": "bars", "x": 960, "y": 860, "n": 60, "w": 1400, "h": 260, "shrink": {"at": .6, "dur": 2.0, "to": .15}, "hud": True}], cam(1.0, 1.15), bgFilter="brightness(.7)")
S(60, {"kind": "office", "time": "night", "calendar": "1967"}, [ch("mid", 640, 990, .95, 'smug', 'think', .4)], [T("BUT...", 1250, 340, 140, GOLD), T("SOMETHING SMART", 1250, 500, 80, WHITE, font='hand', start=1.0)], cam(1.0, 1.15))
S(61, {"kind": "office", "time": "day", "calendar": "1967"}, [ch("mid", 520, 990, .95, 'happy', 'present', .4)], [P(box('BERKSHIRE'), 1250, 600, 1.2, .3, 'drop'), T("A BOX TO BUY BUSINESSES", 1250, 220, 76, GOLD, start=1.0)], cam(1.0, 1.15))
S(62, {"kind": "office", "time": "day", "calendar": "1972"}, [ch("mid", 420, 990, .9, 'grin', 'point', .4)],
  [P(box('BERKSHIRE'), 1250, 700, 1.0, 0, None), P(shield(), 1050, 330, .8, .3, 'drop'), P(candybox(), 1400, 330, .8, 1.3, 'drop'), T("INSURANCE", 1050, 480, 44, WHITE, font='bold', start=.6), T("SEE'S CANDIES", 1400, 480, 44, WHITE, font='bold', start=1.6)], cam(1.0, 1.1))
S(63, {"kind": "office", "time": "day", "calendar": "1990s"}, [ch("warren", 420, 990, .9, 'grin', 'cheer', .4)],
  [P(box('BERKSHIRE'), 1250, 760, .9, 0, None), P(bottle(), 980, 330, .9, .2, 'drop'), P(train(), 1300, 360, .55, 1.0, 'drop'), P(bolt(), 1620, 330, .8, 1.8, 'drop')], cam(1.0, 1.1))
S(64, {"kind": "office", "time": "day", "calendar": "2016"}, [ch("warren", 420, 990, .9, 'laugh', 'present', .4)], [P(box('BERKSHIRE'), 1250, 760, .9, 0, None), P(apple(), 1250, 330, 1.2, .3, 'drop')], cam(1.0, 1.12))
S(65, {"kind": "street", "time": "day", "sign": "SEE'S CANDIES"}, [ch("p3", 560, 990, .9, 'happy', 'hold', .3)], [P(candybox(), 1450, 520, 1.0, .3, 'pop', 'bob')], cam(1.0, 1.15, 960, 540, 900, 560))
S(66, {"kind": "boardroom"}, [ch("mid", 560, 1010, .95, 'worry', 'hold', .4)], [C(25, 1300, 420, 'M', 240, GOLD, dur=1.4), TAG("1972"), P(candybox(), 1300, 700, .8, 1.4, 'pop')], cam(1.0, 1.15))
S(67, {"kind": "boardroom"}, [ch("mid", 560, 1010, .95, 'worry', 'think', .4, sweat=True)], [T("EXPENSIVE?!", 1300, 420, 130, RED), T("(IT FELT LIKE IT)", 1300, 560, 56, WHITE, font='hand', start=1.0)], cam(1.0, 1.18))
S(68, {"kind": "street", "time": "dusk", "sign": "SEE'S CANDIES"}, [ch("p1", 400, 990, .85, 'happy', 'walk', .5, path=[{"t": 0, "x": 300, "y": 990}, {"t": 4, "x": 760, "y": 990}]), ch("p4", 1500, 990, .85, 'grin', 'hold', -.4)],
  [T("$1.95", 960, 220, 80, WHITE), T("$2.10", 960, 320, 90, GOLD, start=1.0), T("$2.25...", 960, 430, 100, GREEN, start=2.0)], cam(1.0, 1.12))
S(69, None, None, None, type='numbers', paper='#e9e2d0', objects=[{"kind": "cash", "x": 960, "y": 1000, "rows": 4, "s": 1.0}],
  items=[NI("", 960, 400, 240, GREEN, .3, counter={"from": 0, "to": 1, "fmt": "B", "dur": 2.0, "dec": 0, "plus": True}), NI("IN PROFITS FROM CANDY", 960, 580, 90, INK, 1.2, font='hand', glow=0)])
SHOTS[-1]["id"] = "n069"
S(70, {"kind": "office", "time": "day", "calendar": "1980"}, [ch("mid", 520, 990, .95, 'smug', 'present', .4)],
  [P(box('BERKSHIRE'), 1250, 700, 1.0, 0, None), CASH(1250, 420, 2, .7, .3), ARROW([[0, 0], [0, 150]], 1250, 470, GREEN, .8, .8)], cam(1.0, 1.12))
S(71, {"kind": "office", "time": "night", "calendar": "1988"}, [ch("mid", 560, 990, .95, 'happy', 'gesture', .4)], [TAG("1988, AGE 58"), T("ONE OF HIS MOST FAMOUS MOVES", 1250, 300, 64, GOLD, start=.6)], cam(1.0, 1.15))
S(72, {"kind": "grocery", "sign": "COCA-COLA"}, [ch("mid", 520, 990, .95, 'grin', 'cheer', .3)],
  [P(bottle(), 1050, 520, 1.0, .2, 'drop'), P(bottle(), 1250, 520, 1.0, .5, 'drop'), P(bottle(), 1450, 520, 1.0, .8, 'drop'), C(1, 1250, 260, 'B', 150, GREEN, dur=1.2, dec=0, unit='+')], cam(1.0, 1.12))
S(73, {"kind": "vault"}, [ch("warren", 500, 1010, 1.0, 'laugh', 'present', .4)],
  [P(bottle(), 1300, 520, 1.3, .2, 'pop', 'bob'), T("$700M+ A YEAR", 1300, 230, 90, GREEN, glow=14, start=.8), T("IN DIVIDENDS", 1300, 820, 60, WHITE, font='hand', start=1.4)], cam(1.0, 1.15), fx=["bills"])
S(74, {"kind": "office", "time": "day", "calendar": "2024"}, [ch("warren", 520, 990, .95, 'smug', 'pocket', .4)],
  [CAL([(0, "YEAR", "1989"), (.6, "YEAR", "1999"), (1.2, "YEAR", "2009"), (1.8, "YEAR", "2019"), (2.4, "YEAR", "2025")], 1300, 400), STAMP("NEVER SOLD", 1300, 720, 80, '#2a7a38', 2.6, 5)], cam(1.0, 1.12))
S([75, 76], None, None, None, type='numbers', paper='#e9e2d0', objects=[],
  items=[NI("BUY SOMETHING GOOD", 960, 260, 90, INK, .2, font='hand', glow=0), NI("↓ IT MAKES MONEY", 960, 420, 90, '#2a7a38', 1.4, font='hand', glow=0),
         NI("↓ BUY MORE GOOD THINGS", 960, 580, 90, '#2a7a38', 2.8, font='hand', glow=0), NI("↻ REPEAT", 960, 780, 140, RED, 4.0, glow=8)])
SHOTS[-1]["id"] = "n075"
S(77, {"kind": "office", "time": "day", "calendar": "1990"}, [ch("warren", 560, 990, 1.0, 'happy', 'present', .4)], [T("GREAT BUSINESSES", 1250, 320, 80, GOLD), T("FAIR PRICES", 1250, 440, 80, GREEN, start=1.0)], cam(1.0, 1.15))
S(78, {"kind": "living", "screen": "#2a4a9a"}, [ch("warren", 960, 1010, 1.05, 'sleep', 'pocket', 0)], [T("HE DID NOTHING.", 960, 160, 100, GOLD, start=.3)], cam(1.0, 1.15))
S(79, {"kind": "office", "time": "night", "calendar": "1990"}, [ch("warren", 560, 990, 1.0, 'smug', 'hold', .4)],
  [CAL([(0, "", "1970"), (.5, "", "1980"), (1.0, "", "1990"), (1.5, "", "2000"), (2.0, "", "2010")], 1300, 400), T("HELD ON. FOR DECADES.", 1300, 720, 72, GOLD, start=1.0)], cam(1.0, 1.12))

# ===================== CHAPTER 5: THE NUMBERS (80-98) =====================
CARD(80, "Chapter 3: Now here's where it gets interesting...")
S(81, {"kind": "office", "time": "day", "calendar": "AGE 30"}, [ch("young", 560, 990, .95, 'happy', 'cheer', .3)], [C(1, 1270, 420, 'M', 220, GREEN, dur=1.2, dec=0), TAG("AGE 30")], cam(1.0, 1.12))
S(82, {"kind": "office", "time": "day", "calendar": "AGE 50"}, [ch("mid", 560, 990, .95, 'smug', 'present', .3)], [C(300, 1270, 420, 'M', 220, GREEN, dur=1.4, unit='~'), TAG("AGE 50")], cam(1.0, 1.12))
S(83, {"kind": "city", "time": "night", "landmark": "skyscraper"}, [ch("mid", 640, 990, 1.0, 'neutral', 'shrug', .3)], [T("A LOT OF MONEY...", 1250, 300, 80, WHITE, font='hand'), T("BUT NOT THE BUFFETT WE KNOW", 1250, 440, 64, GOLD, start=1.2)], cam(1.0, 1.12))
S(84, {"kind": "vault"}, [ch("mid", 560, 1010, 1.0, 'grin', 'cheer', .3)], [C(1, 1270, 420, 'B', 240, GREEN, dur=1.4, dec=0), TAG("MID-50s")], cam(1.0, 1.15), fx=["confetti"])
S(85, None, None, None, type='linechart', title='BUFFETT NET WORTH', points=[[200, 860], [500, 850], [800, 835], [1000, 800], [1150, 720], [1300, 580], [1450, 400], [1620, 180]])
SHOTS[-1]["id"] = "lc085"
S(86, {"kind": "library"}, [ch("housel", 1380, 1010, 1.0, 'happy', 'present', -.4)], [P(book('THE PSYCHOLOGY OF MONEY', '#e8e2cc'), 650, 470, 1.2, .3, 'pop', 'float'), T("MORGAN HOUSEL", 650, 830, 60, WHITE, font='hand', start=1.0)], cam(1.0, 1.15))
S(87, None, None, None, type='numbers', paper='#e9e2d0', objects=[{"kind": "cash", "x": 960, "y": 1000, "rows": 4, "s": 1.0}],
  items=[NI("", 960, 450, 260, GREEN, .2, counter={"from": 0, "to": 84.5, "fmt": "B", "dur": 1.8, "dec": 1}), NI("TOTAL NET WORTH (2018)", 960, 620, 80, INK, 1.4, font='hand', glow=0)])
SHOTS[-1]["id"] = "n087"
S(88, None, None, None, type='chart', chart={"title": "Where the $84.5B came from", "bars": [{"value": .02, "text": "$0.3B", "label": "BEFORE 50", "color": "red"}, {"value": 1.0, "text": "$84.2B", "label": "AFTER 50"}], "note": "99.6%!", "noteAt": 2.4, "noteX": 1250, "noteY": 300})
SHOTS[-1]["id"] = "ch088"
S(89, None, None, None, type='chart', chart={"title": "After his 65th birthday", "bars": [{"value": .04, "text": "$3B", "label": "BEFORE 65", "color": "red"}, {"value": .96, "text": "$81.5B", "label": "AFTER 65"}]})
SHOTS[-1]["id"] = "ch089"
CARD(90, "Read that again. 99% after 50.")
S(91, {"kind": "trading", "mood": "green"}, [ch("warren", 560, 1020, 1.0, 'smug', 'pocket', .3)], [T("GREAT INVESTOR?", 1250, 360, 90, WHITE), T("YES. BUT...", 1250, 500, 90, GOLD, start=1.2)], cam(1.0, 1.12))
S(92, {"kind": "office", "time": "day", "calendar": "2018"}, [ch("warren", 560, 990, 1.0, 'happy', 'gesture', .4)], [C(80, 1270, 420, 'plain', 240, GREEN, dur=1.6, cur=False, unit='+'), T("YEARS INVESTING", 1270, 580, 76, GOLD, start=1.4)], cam(1.0, 1.15))
S(93, {"kind": "park", "time": "day"}, [ch("p2", 760, 990, .9, 'happy', 'idle', .2), ch("p4", 1050, 990, .9, 'sleep', 'idle', -.2)], [T("MOST PEOPLE STOP IN THEIR 60s", 960, 200, 80, GOLD)], cam(1.0, 1.12))
S(94, {"kind": "living"}, [ch("p2", 560, 1010, .95, 'happy', 'hold', .3)], [P(piggy(), 1250, 640, .9, .3, 'drop'), STAMP("CASHED OUT", 1250, 330, 76, start=1.2)], cam(1.0, 1.15))
S(95, {"kind": "boardroom"}, [ch("warren", 960, 1010, 1.05, 'laugh', 'present', 0)], [T("STILL WORKING", 960, 220, 90, GOLD, start=.3), TAG("AGE 90+")], cam(1.0, 1.15))
S(96, {"kind": "stage", "spotX": 760}, [ch("warren", 760, 990, 1.0, 'happy', 'wave', .4), ch("banker", 1300, 990, .95, 'happy', 'clap', -.3)],
  [TAG("DEC 31, 2025"), T("HANDED OVER THE CEO JOB", 960, 220, 76, GOLD, start=.6), T("AT 95", 1300, 400, 120, GREEN, start=1.6)], cam(1.0, 1.12))
S(97, None, None, None, type='numbers', paper='#e9e2d0', objects=[{"kind": "cash", "x": 560, "y": 1000, "rows": 2, "s": .8}, {"kind": "cash", "x": 1360, "y": 1000, "rows": 4, "s": 1.0}],
  items=[NI("+1 YEAR", 560, 400, 140, INK, .2, font='hand', glow=0), NI("= +BILLIONS", 1360, 400, 160, GREEN, 1.2)])
SHOTS[-1]["id"] = "n097"
S(98, {"kind": "hill", "time": "day"}, None, [P(snowball(40), 300, 420, 1, .1, None, 'spin', kf=[{"t": 4, "x": 1500, "y": 820, "s": 3.2, "ease": "in"}]), T("BIGGER SNOWBALL = MORE SNOW", 1100, 220, 70, '#1d3f8f', stroke=WHITE, sw=10)], cam(1.0, 1.12))

# ===================== CHAPTER 6: COMPOUNDING (99-125) =====================
CARD(99, "Chapter 4: The Secret Is Compounding")
S(100, {"kind": "hill", "time": "day"}, [ch("warren", 520, 600, .8, 'happy', 'push', .4)], [P(snowball(50), 700, 560, 1, 0, None), T("\"LIFE IS LIKE A SNOWBALL\"", 1250, 200, 76, '#1d3f8f', stroke=WHITE, sw=10, start=.4)], cam(1.0, 1.12))
S(101, {"kind": "hill", "time": "day"}, None, [T("WET SNOW", 600, 220, 100, '#1d3f8f', stroke=WHITE), T("+ A REALLY LONG HILL", 1250, 340, 90, '#c0392b', stroke=WHITE, start=1.2), ARROW([[0, 0], [600, 220], [1300, 420]], 300, 480, '#c0392b', 1.4, 1.6, 12, 'arrow', '18 12')], cam(1.0, 1.15, 960, 540, 1100, 600))
S(102, {"kind": "office", "time": "day", "calendar": "HOW?"}, [ch("warren", 560, 990, 1.0, 'happy', 'present', .4)], [T("HERE'S HOW IT WORKS", 1250, 330, 80, GOLD)], cam(1.0, 1.12))
S(103, None, None, None, type='numbers', paper='#e9e2d0', objects=[],
  items=[NI("$100", 480, 520, 160, INK, .2, font='hand', glow=0), NI("→ +$20", 1000, 520, 140, '#2a7a38', 1.0, font='hand', glow=0), NI("→ +$24 → +$29...", 1300, 760, 110, GREEN, 2.0)])
SHOTS[-1]["id"] = "n103"
S(104, None, None, None, type='numbers', paper='#e9e2d0', objects=[{"kind": "cash", "x": 560, "y": 1000, "rows": 2, "s": .8}],
  items=[NI("MONEY ON YOUR MONEY", 960, 360, 110, '#2a7a38', .2, font='hand', glow=0), NI("...ON THAT MONEY", 1200, 560, 110, GREEN, 1.6)])
SHOTS[-1]["id"] = "n104"
S(105, {"kind": "office", "time": "day", "calendar": "MATH"}, [ch("warren", 560, 990, 1.0, 'smug', 'think', .4)], [T("LET'S MAKE IT SIMPLE", 1250, 330, 80, GOLD)], cam(1.0, 1.12))
S(106, None, None, None, type='numbers', paper='#e9e2d0', objects=[{"kind": "cash", "x": 960, "y": 1000, "rows": 2, "s": .8}],
  items=[NI("$10,000", 960, 380, 220, '#2a7a38', .2, glow=10), NI("× 20% A YEAR", 960, 600, 140, INK, 1.4, font='hand', glow=0)])
SHOTS[-1]["id"] = "n106"
S(107, {"kind": "factory", "time": "day"}, [ch("warren", 1450, 1000, .9, 'happy', 'present', -.3)], [T("≈ BERKSHIRE'S LONG-RUN AVERAGE", 860, 200, 66, GOLD, stroke=INK)], cam(1.0, 1.1))
def YEARS(line, yrs, val, label, size=230, rows=1, stack=False):
    NUM(line, [NI(f"YEAR {yrs}", 960, 240, 110, INK, .1, font='hand', glow=0), NI("", 960, 560, size, GREEN, .3, counter=val), NI(label, 960, 760, 80, INK, 1.4, font='hand', glow=0)] if label else
        [NI(f"YEAR {yrs}", 960, 240, 110, INK, .1, font='hand', glow=0), NI("", 960, 560, size, GREEN, .3, counter=val)],
        [{"kind": "cash", "x": 960, "y": 1060, "rows": rows, "s": .8 + rows * .1}])
YEARS(108, 10, {"from": 10000, "to": 61917, "fmt": "plain", "dur": 1.4}, "NICE.", rows=1)
YEARS(109, 20, {"from": 61917, "to": 383376, "fmt": "plain", "dur": 1.4}, None, rows=2)
YEARS(110, 30, {"from": 383376, "to": 2373763, "fmt": "plain", "dur": 1.4}, None, 210, rows=3)
YEARS(111, 40, {"from": 2373763, "to": 14697716, "fmt": "plain", "dur": 1.4}, None, 200, rows=4)
NUM(112, [NI("YEAR 50", 960, 220, 110, INK, .1, font='hand', glow=0), NI("", 960, 520, 200, GREEN, .3, counter={"from": 14697716, "to": 91004382, "fmt": "plain", "dur": 2.0}), NI("FROM THE SAME $10,000", 960, 720, 80, INK, 2.2, font='hand', glow=0)],
    [{"kind": "cash", "x": 960, "y": 1060, "rows": 5, "s": 1.3}], fx=["bills"])
S(113, None, None, None, type='chart', chart={"title": "Look at that last part", "bars": [{"value": .16, "text": "$14.7M", "label": "YEARS 1-40"}, {"value": .84, "text": "+$76M", "label": "YEARS 41-50"}]})
SHOTS[-1]["id"] = "ch113"
S([114, 115], None, None, None, type='chart', chart={"title": "The final 10 years", "bars": [{"value": .16, "text": "40 YEARS", "label": "$14.7M"}, {"value": .84, "text": "10 YEARS", "label": "+$76M"}], "note": "MORE THAN ALL 40 COMBINED", "noteAt": 2.6, "noteX": 300, "noteY": 300, "noteSize": 58})
SHOTS[-1]["id"] = "ch114"
CARD(116, "That's compounding.")
S(117, None, None, None, type='linechart', title='SLOW... THEN BOOM', points=[[200, 860], [600, 850], [900, 830], [1150, 790], [1350, 680], [1500, 480], [1640, 160]])
SHOTS[-1]["id"] = "lc117"
S(118, {"kind": "hill", "time": "day"}, [ch("warren", 360, 560, .7, 'grin', 'point', .4)], [T("EXACTLY WHAT HAPPENED TO BUFFETT", 1150, 200, 64, '#1d3f8f', stroke=WHITE, sw=10)], cam(1.0, 1.12))
S(119, {"kind": "hill", "time": "day"}, None, [P(snowball(30), 400, 470, 1, .1, None, 'spin', kf=[{"t": 4, "x": 900, "y": 640, "s": 1.6, "ease": "lin"}]), T("EARLY DECADES:", 1300, 240, 80, '#1d3f8f', stroke=WHITE), T("BUILDING THE SNOWBALL", 1300, 340, 70, '#1d3f8f', stroke=WHITE, start=.8)], cam(1.0, 1.1))
S(120, {"kind": "hill", "time": "day"}, None, [P(snowball(60), 700, 600, 1, .1, None, 'spin', kf=[{"t": 3, "x": 1500, "y": 860, "s": 4.0, "ease": "in"}]), T("LATER DECADES: THE AVALANCHE", 960, 200, 80, RED, stroke=WHITE)], cam(1.0, 1.2), shake=[{"at": 2.4, "dur": .8, "amp": 12}])
S(121, {"kind": "library"}, [ch("housel", 1380, 1010, 1.0, 'think', 'think', -.4)], [T("ONE MORE CALCULATION", 650, 330, 80, GOLD)], cam(1.0, 1.15))
S(122, None, None, None, type='triptych', panels=[
    {"set": {"kind": "office", "time": "day", "calendar": "AGE 30-60"}, "chars": [ch("mid", 960, 990, 1.2, 'neutral', 'idle', 0)], "layers": [T("START 30, RETIRE 60", 960, 200, 80, GOLD, hud=False)], "cx": 960, "cy": 540, "k": 1.0},
    {"set": {"kind": "vault"}, "chars": [ch("warren", 960, 1010, 1.2, 'happy', 'cheer', 0)], "layers": [T("START 11, NEVER STOP", 960, 200, 80, GREEN, hud=False)], "cx": 960, "cy": 540, "k": 1.0, "at": 1.4, "from": "right"}])
SHOTS[-1]["id"] = "tr122"
S(123, None, None, None, type='triptych', panels=[
    {"type": "numbers", "paper": "#efe5d5", "items": [NI("", 480, 540, 170, RED, .2, counter={"from": 0, "to": 12, "fmt": "M", "dur": 1.4, "dec": 0}), NI("SAME SKILL", 480, 720, 60, INK, 1.2, font='hand', glow=0)]},
    {"type": "numbers", "paper": "#e3eedd", "items": [NI("", 480, 540, 170, GREEN, .8, counter={"from": 0, "to": 100, "fmt": "B", "dur": 1.6, "dec": 0, "plus": True}), NI("MORE TIME", 480, 720, 60, INK, 1.8, font='hand', glow=0)], "at": .6, "from": "right"}])
SHOTS[-1]["id"] = "tr123"
S(124, None, None, None, type='numbers', paper='#e9e2d0', objects=[],
  items=[NI("NOT $100 BILLION.", 960, 400, 130, INK, .2, font='hand', glow=0), NI("$12 MILLION.", 960, 640, 200, RED, 1.4)])
SHOTS[-1]["id"] = "n124"
CARD(125, "The difference wasn't talent. It was time.")

# ===================== CHAPTER 7: WHY PEOPLE MISS IT (126-147) =====================
CARD(126, "Chapter 5: Why Most People Never See the Big Money")
S(127, {"kind": "park", "time": "day"}, [ch("p2", 760, 990, .95, 'angry', 'hip', .3)], [P(sapling(), 1250, 920, 1.3, .2, 'grow', hud=False), T("LEAVE IT ALONE", 1250, 240, 96, GOLD), T("(THE HARD PART)", 1250, 360, 60, WHITE, font='hand', start=1.2)], cam(1.0, 1.15))
S(128, {"kind": "hill", "time": "day"}, [ch("p4", 900, 820, .8, 'angry', 'push', -.3)], [P(snowball(50), 700, 760, 1, 0, None, kf=[{"t": 1.5, "s": .2, "ease": "in"}]), STAMP("INTERRUPTED", 1250, 300, 80, start=1.2)], cam(1.0, 1.12))
S(129, {"kind": "trading", "mood": "red"}, [ch("p2", 560, 1020, .95, 'panic', 'panic', .3)], [STAMP("SELL!", 1250, 330, 120, start=.4), STAMP("SELL!!", 1450, 560, 100, start=1.2, rot=8)], cam(1.0, 1.15), shake=[{"at": .4, "dur": .5, "amp": 8}])
S(130, {"kind": "street", "time": "day", "sign": "SHOP"}, [ch("p1", 560, 990, .9, 'grin', 'hold', .3)], [P(moneybag('$'), 760, 760, .6, 0, None, hud=False, kf=[{"t": 1.5, "s": .1}]), T("SPENT IT", 1300, 300, 110, RED)], cam(1.0, 1.12))
S(131, {"kind": "office", "time": "night", "calendar": "YEAR 2"}, [ch("p4", 640, 990, .95, 'sleep', 'idle', .3)], [T("TOO SLOW...", 1250, 330, 100, WHITE, font='hand'), T("ZZZ", 900, 560, 80, '#9fd6f5', start=.8)], cam(1.0, 1.15))
S(132, None, None, None, type='linechart', title='QUIT HERE?!', points=[[200, 860], [500, 850], [800, 835], [1000, 800], [1150, 720], [1300, 580], [1450, 400], [1620, 180]])
SHOTS[-1]["id"] = "lc132"
S(133, {"kind": "office", "time": "day", "calendar": "OMAHA"}, [ch("warren", 960, 990, 1.05, 'smug', 'pocket', 0)], [T("BUFFETT DID THE OPPOSITE", 960, 200, 84, GOLD)], cam(1.0, 1.15))
S(134, {"kind": "house", "time": "day"}, [ch("warren", 480, 1000, 1.0, 'happy', 'wave', .3)], [T("BELOW HIS MEANS", 1250, 220, 90, GOLD)], cam(1.0, 1.12))
S(135, {"kind": "house", "time": "dusk"}, [ch("warren", 480, 1000, 1.0, 'happy', 'idle', .3)], [TAG("BOUGHT 1958"), T("$31,500", 1350, 230, 120, GREEN, glow=12, start=.6), T("STILL HIS HOME", 1350, 350, 60, WHITE, font='hand', start=1.4)], cam(1.0, 1.15))
S(136, {"kind": "street", "time": "day", "sign": "DRIVE-THRU"}, [ch("warren", 560, 990, 1.0, 'happy', 'hold', .3)], [P(breakfast(), 1300, 560, 1.4, .3, 'pop', 'bob'), T("BREAKFAST: UNDER $3.20", 1300, 260, 70, GOLD, start=.8)], cam(1.0, 1.15))
S(137, {"kind": "trading", "mood": "red"}, [ch("p2", 1200, 1020, .85, 'panic', 'panic', -.3, path=[{"t": 0, "x": 1200, "y": 1020}, {"t": 3, "x": 2100, "y": 1020}]), ch("warren", 520, 1020, 1.0, 'smug', 'idle', .3)],
  [T("EVERYONE PANICKED", 960, 200, 80, RED, stroke=WHITE)], cam(1.0, 1.12), shake=[{"at": .3, "dur": .5, "amp": 6}])
S(138, {"kind": "trading", "mood": "red"}, [ch("warren", 640, 1020, 1.0, 'happy', 'walk', .5, path=[{"t": 0, "x": 400, "y": 1020}, {"t": 3, "x": 900, "y": 1020}])], [P(basket(), 1350, 560, 1.1, .3, 'pop', 'bob'), T("HE WENT SHOPPING", 1350, 300, 80, GREEN, start=.6)], cam(1.0, 1.12))
S(139, None, None, None, type='card', text='"Be fearful when others are greedy, and greedy when others are fearful."', by='word')
SHOTS[-1]["id"] = "c139"
S(140, {"kind": "office", "time": "night", "calendar": "SEP 2008"}, [ch("warren", 560, 990, 1.0, 'neutral', 'idle', .3)], [CAL([(0, "SEP", "15"), (.6, "SEP", "23")], 1300, 420, circle=1.0), TAG("2008")], cam(1.0, 1.15))
S(141, {"kind": "city", "time": "red", "landmark": "skyscraper"}, [ch("p2", 560, 990, .9, 'panic', 'panic', .3), ch("p1", 1400, 990, .85, 'panic', 'panic', -.3)],
  [P(newspaper('BANKS COLLAPSE'), 960, 320, 1.4, .3, 'drop', 'swing')], cam(1.0, 1.15), shake=[{"at": .3, "dur": .6, "amp": 10}], fx=["dust"])
S(142, {"kind": "boardroom"}, [ch("warren", 560, 1010, 1.0, 'smug', 'present', .4), ch("banker", 1350, 1010, .95, 'worry', 'idle', -.4, sweat=True)],
  [T("GOLDMAN SACHS", 960, 200, 80, GOLD), C(5, 960, 420, 'B', 180, GREEN, dur=1.2, dec=0, start=.8), TAG("AGE 78")], cam(1.0, 1.12))
S(143, None, None, None, type='numbers', paper='#e9e2d0', objects=[{"kind": "cash", "x": 960, "y": 1000, "rows": 3, "s": .9}],
  items=[NI("", 960, 420, 240, GREEN, .2, counter={"from": 0, "to": 500, "fmt": "M", "dur": 1.6, "dec": 0}), NI("EVERY YEAR (10% DIVIDEND)", 960, 600, 80, INK, 1.4, font='hand', glow=0)])
SHOTS[-1]["id"] = "n143"
S(144, {"kind": "boardroom"}, [ch("warren", 560, 1010, 1.0, 'grin', 'gesture', .4)], [DOC([{"text": "+ WARRANTS:"}, {"text": "buy shares cheaply later", "hl": True}], 1250, 450, 640, "THE DEAL", 46)], cam(1.0, 1.15))
S(145, {"kind": "city", "time": "red", "landmark": "skyscraper"}, [ch("warren", 960, 990, 1.05, 'smug', 'pocket', 0)], [T("THE WORLD PANICKED", 960, 200, 80, RED, stroke=WHITE), T("HE MADE A GREAT DEAL", 960, 330, 70, GREEN, start=1.4)], cam(1.0, 1.15))
S(146, {"kind": "hill", "time": "day"}, None, [P(snowball(50), 300, 420, 1, .1, None, 'spin', kf=[{"t": 4, "x": 1400, "y": 800, "s": 2.6, "ease": "lin"}]), T("KEEP ROLLING", 1150, 220, 100, '#1d3f8f', stroke=WHITE)], cam(1.0, 1.12))
S([147, 148], {"kind": "office", "time": "night", "calendar": "80 YEARS"}, [ch("warren", 560, 990, 1.0, 'smug', 'hip', .4)],
  [STAMP("NOT CRASHES", 1300, 280, 64, start=.3), STAMP("NOT HYPE", 1300, 440, 64, start=1.0, rot=6), STAMP("NOT BOREDOM", 1300, 600, 64, start=1.7), T("80+ YEARS", 1300, 800, 90, GOLD, start=2.8)], cam(1.0, 1.15))

# ===================== CHAPTER 8: LESSONS (149-164) =====================
CARD(149, "Chapter 6: What This Means for You")
S(150, {"kind": "park", "time": "day"}, [ch("p3", 560, 990, .95, 'happy', 'present', .3)], [T("#1  START NOW", 1250, 260, 110, GOLD), P(sapling(), 1250, 900, 1.2, .8, 'grow', hud=False)], cam(1.0, 1.12))
S(151, {"kind": "park", "time": "day"}, [ch("p3", 560, 990, .95, 'neutral', 'shrug', .3)], [STAMP("NOT \"WHEN I EARN MORE\"", 1250, 320, 56, start=.3), STAMP("NOT \"WHEN LIFE SETTLES\"", 1250, 500, 56, start=1.4, rot=5)], cam(1.0, 1.12))
S(152, {"kind": "hill", "time": "day"}, None, [ARROW([[0, 0], [600, 220], [1300, 420]], 300, 380, '#c0392b', .3, 2.0, 12, 'arrow', '18 12'), T("START EARLY = LONGER HILL", 1100, 220, 76, '#1d3f8f', stroke=WHITE)], cam(1.0, 1.12))
S(153, None, None, None, type='numbers', paper='#e9e2d0', objects=[{"kind": "cash", "x": 560, "y": 1000, "rows": 1, "s": .7}],
  items=[NI("SMALL AMOUNTS MATTER", 960, 380, 110, '#2a7a38', .2, font='hand', glow=0), NI("TIME DOES THE HEAVY LIFTING", 960, 600, 80, INK, 1.4, font='hand', glow=0)])
SHOTS[-1]["id"] = "n153"
S(154, {"kind": "office", "time": "day", "calendar": "EVERY MONTH"}, [ch("p2", 560, 990, .95, 'happy', 'type', .3)], [T("#2  BE CONSISTENT", 1250, 300, 100, GOLD)], cam(1.0, 1.12))
S(155, {"kind": "trading", "mood": "green"}, [ch("warren", 560, 1020, 1.0, 'neutral', 'shrug', .3)], [STAMP("NOT ONE LUCKY BET", 1250, 400, 70, start=.4)], cam(1.0, 1.12))
S(156, {"kind": "office", "time": "day", "calendar": "DECADES"}, [ch("warren", 560, 990, 1.0, 'happy', 'gesture', .3)], [T("✓", 1100, 330, 120, GREEN, start=.3), T("✓", 1300, 330, 120, GREEN, start=.9), T("✓", 1500, 330, 120, GREEN, start=1.5), T("AGAIN AND AGAIN", 1300, 520, 80, GOLD, start=2.0)], cam(1.0, 1.12))
S(157, {"kind": "office", "time": "night", "calendar": "MONTHLY"}, [ch("p3", 560, 990, .95, 'happy', 'hold', .3)],
  [CAL([(0, "JAN", "1"), (.5, "FEB", "1"), (1.0, "MAR", "1"), (1.5, "APR", "1"), (2.0, "MAY", "1")], 1300, 400), P(coin(), 1600, 700, .8, .4, 'drop', 'spin')], cam(1.0, 1.12))
S(158, {"kind": "hill", "time": "day"}, [ch("p4", 400, 520, .7, 'happy', 'push', .4)], [P(snowball(50), 600, 500, 1, 0, None, 'spin'), T("#3  DON'T INTERRUPT IT", 1250, 220, 84, '#1d3f8f', stroke=WHITE)], cam(1.0, 1.12))
S(159, {"kind": "hill", "time": "day"}, None, [P(snowball(90), 960, 600, 1, 0, None, kf=[{"t": 1.2, "s": .15, "ease": "in"}]), T("PULL OUT. PANIC. QUIT.", 960, 220, 80, RED, stroke=WHITE), STAMP("BACK TO ZERO", 960, 420, 72, start=1.4)], cam(1.0, 1.12))
S(160, {"kind": "park", "time": "day"}, [ch("p2", 480, 990, .9, 'happy', 'cheer', .3), ch("p1", 1440, 990, .9, 'happy', 'cheer', -.3)], [T("#4  IT'S NEVER TOO LATE", 960, 240, 100, GOLD)], cam(1.0, 1.12), fx=["confetti"])
S(161, None, None, None, type='chart', chart={"title": "Buffett's fortune", "bars": [{"value": .03, "text": "1%", "label": "BEFORE 50", "color": "red"}, {"value": 1.0, "text": "99%", "label": "AFTER 50"}]})
SHOTS[-1]["id"] = "ch161"
S(162, {"kind": "street", "time": "day", "sign": "MAIN ST"}, [ch("young", 480, 990, .9, 'happy', 'wave', .3), ch("mid", 960, 990, .9, 'happy', 'idle', 0), ch("warren", 1440, 990, .9, 'happy', 'idle', -.3)],
  [T("30", 480, 330, 110, GOLD, start=.2), T("40", 960, 330, 110, GOLD, start=.8), T("50", 1440, 330, 110, GOLD, start=1.4)], cam(1.0, 1.1))
S(163, {"kind": "city", "time": "dusk", "landmark": "tower"}, [ch("p3", 760, 990, 1.0, 'grin', 'cheer', .3)], [T("YOUR BIGGEST MONEY YEARS", 1250, 300, 70, WHITE), T("COULD BE AHEAD", 1250, 420, 90, GOLD, start=1.0)], cam(1.0, 1.15), fx=["bokeh"])
S(164, {"kind": "park", "time": "dusk"}, [ch("p1", 1060, 990, .8, 'happy', 'idle', .2), ch("p2", 1360, 990, .8, 'happy', 'idle', -.2)], [T("SOMEONE PLANTED A TREE", 700, 220, 76, GOLD), T("A LONG TIME AGO", 700, 330, 64, WHITE, font='hand', start=1.6)], cam(1.0, 1.12))

# ===================== CHAPTER 9: OUTRO (165-175) =====================
S(165, {"kind": "trading", "mood": "green"}, [ch("warren", 560, 1020, 1.0, 'smug', 'pocket', .3)], [STAMP("NOT FAST", 1250, 400, 100, start=.4)], cam(1.0, 1.12))
S(166, None, None, None, type='linechart', title='SLOWLY... THEN ALL AT ONCE', points=[[200, 860], [700, 845], [1000, 820], [1200, 760], [1380, 620], [1520, 420], [1640, 170]])
SHOTS[-1]["id"] = "lc166"
S(167, None, None, None, type='triptych', panels=[
    {"set": {"kind": "grocery", "sign": "BUFFETT &amp; SON"}, "chars": [ch("kid", 960, 990, 1.2, 'grin', 'hold', 0)], "layers": [T("1936", 960, 200, 90, GOLD, hud=False)], "cx": 960, "cy": 540, "k": 1.0},
    {"set": {"kind": "vault"}, "chars": [ch("warren", 960, 1010, 1.2, 'laugh', 'cheer', 0)], "layers": [T("TODAY", 960, 200, 90, GREEN, hud=False)], "cx": 960, "cy": 540, "k": 1.0, "at": 1.4, "from": "right"}])
SHOTS[-1]["id"] = "tr167"
S(168, {"kind": "office", "time": "night", "calendar": "SECRET?"}, [ch("warren", 560, 990, 1.0, 'happy', 'shrug', .3)], [STAMP("NO SECRET FORMULA", 1250, 400, 70, start=.4)], cam(1.0, 1.12))
S(169, {"kind": "hill", "time": "dusk"}, [ch("warren", 420, 560, .75, 'happy', 'push', .4)], [P(snowball(60), 640, 540, 1, 0, None, 'spin'), T("PATIENCE", 1350, 220, 80, GOLD, start=.2), T("DISCIPLINE", 1350, 330, 80, GOLD, start=1.0), T("A LONG HILL", 1350, 440, 80, GOLD, start=1.8)], cam(1.0, 1.12))
S(170, {"kind": "park", "time": "day"}, [ch("p3", 560, 990, .95, 'happy', 'idle', .3)], [T("BEST TIME TO PLANT A TREE:", 1250, 260, 64, WHITE), T("YEARS AGO", 1250, 380, 96, GOLD, start=1.0)], cam(1.0, 1.12))
S(171, {"kind": "park", "time": "day"}, [ch("p3", 560, 990, .95, 'grin', 'cheer', .3)], [P(sapling(), 1250, 900, 1.3, .2, 'grow', hud=False), T("SECOND-BEST TIME:", 1250, 260, 64, WHITE), T("TODAY", 1250, 400, 140, GREEN, start=.8, glow=12)], cam(1.0, 1.15))
S([172, 173], {"kind": "stage", "spotX": 600, "screen": "#1f4d3a"}, [ch("warren", 600, 990, 1.05, 'happy', 'wave', .4)], [T("WEALTH PADDIES SCHOOL", 1250, 300, 76, GOLD, start=.3), T("SUBSCRIBE", 1250, 440, 110, WHITE, start=1.4, box={"fill": "#d42a2a", "stroke": INK, "pad": 24})], cam(1.0, 1.12))
S(174, {"kind": "living", "screen": "#1f4d3a"}, [ch("warren", 560, 1010, 1.0, 'happy', 'gesture', .4)], [T("HOW OLD WERE YOU", 1250, 300, 80, WHITE), T("WHEN YOU STARTED INVESTING?", 1250, 420, 64, GOLD, start=1.0), T("TELL US BELOW", 1250, 560, 60, GREEN, font='hand', start=2.0)], cam(1.0, 1.12))
S(175, {"kind": "city", "time": "dusk", "landmark": "skyscraper"}, [ch("warren", 960, 990, 1.1, 'laugh', 'wave', 0)], [T("SEE YOU IN THE NEXT ONE", 960, 220, 90, GOLD, start=.3)], cam(1.0, 1.2), fx=["bokeh"])

# ---------------- sanity: every line covered exactly once, in order ----------------
cov = []
for sh in SHOTS: cov += list(range(sh["lines"][0], sh["lines"][1] + 1))
assert cov == list(range(len(LINES))), [(i, c) for i, c in enumerate(cov) if c != i][:5]
for sh in SHOTS:
    if sh.get("type") == "card" and sh.get("text") is None: sh["text"] = LINES[sh["lines"][0]]
    if sh.get("type") is None and not sh.get("set") and not sh.get("bg"):
        sh["type"] = "numbers"; sh.setdefault("paper", "#e9e2d0"); sh.setdefault("items", []); sh.setdefault("objects", [])
tl = {"fps": 30, "audio": "audio/voice.wav", "cast": CAST, "shots": SHOTS}
json.dump(tl, open(os.path.join(H, 'timeline.json'), 'w'), indent=1)
print(len(SHOTS), "shots for", len(LINES), "lines")
