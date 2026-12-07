#!/usr/bin/env python3
"""Genereert de plaat van de basis (SVG) uit fcd.fcd.yaml: perspectieven, principles, policies,
quality gates en stappen. De policy is de kern; principles en perspectieven zijn labels op de policy."""
import sys, os, yaml
from xml.sax.saxutils import escape
from PIL import ImageFont

src, dst = sys.argv[1], sys.argv[2]
docs = [d for d in yaml.safe_load_all(open(src)) if d]
by = {}
for d in docs: by.setdefault(d["kind"], []).append(d)
name = lambda d: d["metadata"]["name"]
title = lambda d: d["metadata"].get("title", name(d))
spec = lambda d: d.get("spec") or {}

W = 3840
FONT = "Segoe UI, Inter, sans-serif"
FD = os.environ.get("FCD_FONTS", "/usr/share/fonts/opentype/inter/")
INK, MUTED, RULE, BG = "#1F2937", "#5B6472", "#DDE2E9", "#F2F4F7"
C_GAP = "#8A3FC2"
# Een kleur per perspectief, in de volgorde van het bestand.
PCOLORS = ["#7B3FB2", "#4C6FFF", "#C56A00", "#2176C7", "#239B45", "#1AA6B7", "#8A6D1F", "#C0392B", "#3D5A80", "#D0458C"]
_f = {}
def tw(s, size, bold=False):
    k = (size, bold)
    if k not in _f: _f[k] = ImageFont.truetype(FD + ("Inter-Bold.otf" if bold else "Inter-Regular.otf"), size)
    return _f[k].getlength(s)
def wrap(s, size, bold, maxw):
    lines, cur = [], ""
    for w in s.split(" "):
        t = (cur + " " + w).strip()
        if cur and tw(t, size, bold) > maxw: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]
out = []; add = out.append
def text(x, y, s, size, bold=False, fill=INK, anchor="start", ls=0):
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{700 if bold else 400}" '
        f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}">{escape(s)}</text>')
def rect(x, y, w, h, fill, rx=0, stroke=None, sw=0, dash=None):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    if dash: st += f' stroke-dasharray="{dash}"'
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}/>')
def diamond(x, y, r=13, fill=INK):
    add(f'<path d="M{x:.1f},{y-r:.1f} l{r},{r} l-{r},{r} l-{r},-{r} z" fill="{fill}"/>')
def chip(x, y, s, color, size=20, dashed=False, solid=False):
    w, h = tw(s, size, True) + 28, size + 16
    if dashed: rect(x, y, w, h, "#FFFFFF", rx=h/2, stroke=C_GAP, sw=2.5, dash="8 6"); fc = C_GAP
    elif solid: rect(x, y, w, h, color, rx=h/2); fc = "#FFFFFF"
    else: rect(x, y, w, h, color + "1A", rx=h/2, stroke=color, sw=2); fc = color
    text(x + w/2, y + h/2 + size*0.36, s, size, True, fc, "middle")
    return w

pers = by.get("Perspective", [])
prins = by.get("Principle", [])
pols = by.get("Policy", [])
gates = by.get("QualityGate", [])
steps = {name(s): s for s in by.get("Step", [])}
PCOL = {name(p): PCOLORS[i % len(PCOLORS)] for i, p in enumerate(q for q in pers if not spec(q).get("placeholder"))}
PERS = {name(p): p for p in pers}
PRIN = {name(p): p for p in prins}
porder = next((spec(p).get("steps") for p in by.get("Pipeline", []) if spec(p).get("steps")), [])
porder = [n for n in porder if n in steps and spec(steps[n]).get("status") != "backlog"]
backlog = [s for s in by.get("Step", []) if spec(s).get("status") == "backlog"]
num = {n: i + 1 for i, n in enumerate(porder)}

# ------------------------------------------------------------ kop
AX, AW = 60, W - 120
text(AX, 112, "De basis van FCD", 68, True)
text(AX + 2, 162, f"De policy is de kern; principles en perspectieven zijn labels  ·  gegenereerd uit {os.path.basename(src)}", 28, False, MUTED)
x = AX
for n, s in [(len(pols), "policies"), (len(prins), "principles"), (len(pers), "perspectieven"), (len(gates), "quality gates"), (len(porder), "stappen")]:
    text(x, 236, str(n), 44, True); x += tw(str(n), 44, True) + 12
    text(x, 236, s, 28, False, MUTED); x += tw(s, 28) + 48
if backlog:
    add('<g class="backlog">'); chip(x, 236 - 30, f"{len(backlog)} stappen in de backlog", C_GAP, 22, dashed=True); add('</g>')

# ------------------------------------------------------------ perspectieven
PY = 290
add(f'<rect x="{AX}" y="{PY}" width="{AW}" height="0" rx="24" fill="#FFFFFF"/>'); _pidx = len(out) - 1
text(AX + 36, PY + 62, f"Perspectieven ({len(pers)})", 36, True)
text(AX + 36 + tw(f"Perspectieven ({len(pers)})", 36, True) + 24, PY + 60, "de view op een policy; een policy heeft er één of meer", 24, False, MUTED)
x, y = AX + 36, PY + 100
for p in pers:
    d = spec(p).get("description")
    w = tw(title(p), 22, True) + 28 + (tw(d, 22) + 16 if d else 0)
    if x + w > AX + AW - 36: x = AX + 36; y += 56
    if spec(p).get("placeholder"):
        cw = chip(x, y, title(p), C_GAP, 22, dashed=True)
    else:
        cw = chip(x, y, title(p), PCOL[name(p)], 22)
    if d: text(x + cw + 12, y + 27, d, 22, False, MUTED); cw += tw(d, 22) + 12
    x += cw + 36
PH = y + 38 + 34 - PY
out[_pidx] = f'<rect x="{AX}" y="{PY}" width="{AW}" height="{PH:.1f}" rx="24" fill="#FFFFFF"/>'

# ------------------------------------------------------------ pipeline: stappen en quality gates
SY = PY + PH + 40
gtitle = {name(g): title(g) for g in gates}
SH = 330 if backlog else 250
rect(AX, SY, AW, SH, "#FFFFFF", rx=24)
text(AX + 36, SY + 62, "Pipeline", 36, True)
text(AX + 36 + tw("Pipeline", 36, True) + 24, SY + 60, "de stappen in volgorde; een stap toetst één policy, een quality gate één of meer", 24, False, MUTED)
items = []   # ("gate", naam) of ("step", naam)
for n in porder:
    for g in gates:
        if n in (spec(g).get("beforeSteps") or []) and spec(steps[n]).get("gate") != name(g): items.append(("gate", name(g)))
    items.append(("step", n))
SFS, GAPS = 22, 14
def iw(it):
    if it[0] == "gate": return tw(gtitle[it[1]], SFS, True) + 60
    return tw(f"{num[it[1]]}. {title(steps[it[1]])}", SFS, True) + 32
tot = sum(iw(i) for i in items) + GAPS * (len(items) - 1)
scale = (AW - 72) / tot
x, by0 = AX + 36, SY + 130
spos = {}
lvl = None
for it in items:
    w = iw(it) * scale
    if it[0] == "gate":
        diamond(x + 20, by0 + 23); text(x + 42, by0 + 31, gtitle[it[1]], SFS, True)
    else:
        st = steps[it[1]]
        l = spec(st).get("level") or "subProduct"
        if l != lvl:
            text(x + 2, by0 - 14, "PER CONTAINER" if l == "container" else "HET SUBPRODUCT", 17, True, MUTED, ls=2); lvl = l
        rect(x, by0, w, 46, "#FFFFFF", rx=12, stroke=INK, sw=2)
        text(x + w/2, by0 + 31, f"{num[it[1]]}. {title(st)}", SFS, True, INK, "middle")
        spos[it[1]] = (x, w)
    x += w + GAPS * scale
# accolade per quality gate onder de stappen, uit spec.gate van de stap
grp = []
for n in porder:
    g = spec(steps[n]).get("gate")
    if grp and grp[-1][0] == g: grp[-1][1].append(n)
    else: grp.append((g, [n]))
yb = by0 + 64
for g, ns in grp:
    if not g: continue
    x1 = spos[ns[0]][0]; x2 = spos[ns[-1]][0] + spos[ns[-1]][1]
    add(f'<path d="M{x1+4:.1f},{yb} v10 H{x2-4:.1f} v-10" fill="none" stroke="{MUTED}" stroke-width="2.5"/>')
    lw = tw(gtitle[g], 21, True) + 34
    diamond((x1 + x2) / 2 - lw / 2 + 10, yb + 36, 10); text((x1 + x2) / 2 - lw / 2 + 28, yb + 44, gtitle[g], 21, True)
if backlog:
    add('<g class="backlog">')
    x, y = AX + 36, SY + 260
    text(x, y + 30, "BACKLOG", 18, True, C_GAP, ls=2); x += tw("BACKLOG", 18, True) + 40
    for st in backlog:
        s = title(st) + (f"  ·  {gtitle[spec(st)['gate']]}" if spec(st).get("gate") in gtitle else "")
        w = tw(s, SFS) + 32
        rect(x, y, w, 46, "#FFFFFF", rx=12, stroke=C_GAP, sw=2.5, dash="8 6")
        text(x + w/2, y + 31, s, SFS, False, C_GAP, "middle")
        x += w + 18
    add('</g>')

# ------------------------------------------------------------ policies per quality gate
KY = SY + SH + 40
_kidx = len(out); add("")
text(AX + 36, KY + 62, f"Policies ({len(pols)})", 36, True)
text(AX + 36 + tw(f"Policies ({len(pols)})", 36, True) + 24, KY + 60,
     "per quality gate, in de volgorde van de pipeline  ·  P: het principle (het waarom)  ·  gekleurd: de perspectieven", 24, False, MUTED)
first = {}
for i, n in enumerate(porder):
    first.setdefault(spec(steps[n]).get("gate"), i)
gord = sorted(gates, key=lambda g: first.get(name(g), len(porder)))
ingate = {p for g in gates for p in (spec(g).get("policies") or [])}
PL = {name(p): p for p in pols}
cols = [(g, [PL[n] for n in (spec(g).get("policies") or []) if n in PL]) for g in gord]
zonder = [p for p in pols if name(p) not in ingate]
NC = len(cols) + (2 if zonder else 0)
CG = 28
cw = (AW - 72 - CG * (NC - 1)) / NC
TFS, TLH = 25, 32
CW = cw - 24   # de kaart staat in het vlak van de kolom
def card(p, x, y, draw=True):
    """Kaart van een policy; geeft de hoogte terug."""
    pad = 20; iw_ = CW - 2 * pad
    yy = y + pad + 24
    tl = wrap(title(p), TFS, True, iw_)
    if draw:
        for k, l in enumerate(tl): text(x + pad, yy + k * TLH, l, TFS, True)
    yy += len(tl) * TLH + 6
    # principles: label met de tekst uit spec.statement
    for pr in spec(p).get("principles") or []:
        st = spec(PRIN[pr]).get("statement", pr) if pr in PRIN else pr
        ls_ = wrap(st, 20, False, iw_ - 64)
        h = len(ls_) * 26 + 14
        if draw:
            add(f'<g class="principle" data-name="{escape(pr)}">')
            rect(x + pad, yy, iw_, h, BG, rx=10)
            text(x + pad + 14, yy + 25, "P", 17, True, MUTED)
            for k, l in enumerate(ls_): text(x + pad + 40, yy + 25 + k * 26, l, 20)
            add('</g>')
        yy += h + 8
    # perspectieven en keuzes als chips
    xx = x + pad; yy += 4
    chips_ = [(title(PERS[q]) if q in PERS else q, PCOL.get(q, MUTED), False) for q in spec(p).get("perspectives") or []]
    chips_ += [(f"keuze: {d}", INK, True) for d in spec(p).get("decisions") or []]
    for s, c, keuze in chips_:
        w = tw(s, 18, True) + 26
        if xx + w > x + pad + iw_: xx = x + pad; yy += 40
        if draw:
            if keuze: rect(xx, yy, w, 32, "#FFFFFF", rx=16, stroke=INK, sw=1.5); text(xx + w/2, yy + 22, s, 18, True, INK, "middle")
            else: chip(xx, yy, s, c, 18)
        xx += w + 8
    yy += 40
    # de stap die de policy toetst
    for n in porder:
        if spec(steps[n]).get("policy") == name(p):
            if draw: text(x + pad, yy + 22, f"Getoetst door stap {num[n]}. {title(steps[n])}", 20, True, MUTED)
            yy += 32
    for st in backlog:
        if spec(st).get("policy") == name(p):
            if draw:
                add('<g class="backlog">'); text(x + pad, yy + 22, f"Stap in de backlog: {title(st)}", 20, True, C_GAP); add('</g>')
            yy += 32
    h = yy - y + pad - 8
    if draw: out.insert(_cardidx[0], f'<rect x="{x:.1f}" y="{y:.1f}" width="{CW:.1f}" height="{h:.1f}" rx="14" fill="#FFFFFF" stroke="{RULE}" stroke-width="2"/>')
    return h
_cardidx = [0]
TOP = KY + 120
CARDG = 18
maxy = TOP
colx = lambda i: AX + 36 + i * (cw + CG)
for i, (g, ps) in enumerate(cols):
    x = colx(i); y = TOP
    rect(x, y, cw, 0, BG); hdr = len(out) - 1
    diamond(x + 26, y + 40); text(x + 50, y + 49, title(g), 30, True)
    text(x + cw - 20, y + 48, f"{len(ps)}", 30, True, MUTED, "end")
    sub = f"goedkeurder: {spec(g)['approver']}" if spec(g).get("approver") else ""
    if sub: text(x + 20, y + 84, sub, 20, False, MUTED)
    y += 104
    for p in ps:
        _cardidx[0] = len(out); y += card(p, x + 12, y) + CARDG
    out[hdr] = f'<rect x="{x:.1f}" y="{TOP:.1f}" width="{cw:.1f}" height="{y - TOP + 0:.1f}" rx="18" fill="{BG}"/>'
    maxy = max(maxy, y)
if zonder:
    x = colx(len(cols)); y0 = TOP
    rect(x, y0, 2 * cw + CG, 0, BG); hdr = len(out) - 1
    text(x + 20, y0 + 49, "Zonder quality gate", 30, True)
    text(x + 2 * cw + CG - 20, y0 + 48, f"{len(zonder)}", 30, True, MUTED, "end")
    text(x + 20, y0 + 84, "policies die geen quality gate toetst", 20, False, MUTED)
    hs = [card(p, 0, 0, draw=False) + CARDG for p in zonder]
    half, acc, split = sum(hs) / 2, 0, len(zonder)
    for k, h in enumerate(hs):
        if acc + h / 2 > half: split = k; break
        acc += h
    ys = []
    for c, part in enumerate([zonder[:split], zonder[split:]]):
        y = y0 + 104; xx = x + c * (cw + CG)
        for p in part:
            _cardidx[0] = len(out); y += card(p, xx + 12, y) + CARDG
        ys.append(y)
    out[hdr] = f'<rect x="{x:.1f}" y="{y0:.1f}" width="{2*cw+CG:.1f}" height="{max(ys) - y0:.1f}" rx="18" fill="{BG}"/>'
    maxy = max(maxy, max(ys))
KH = maxy - KY + 36
out[_kidx] = f'<rect x="{AX}" y="{KY}" width="{AW}" height="{KH:.1f}" rx="24" fill="#FFFFFF"/>'
H = int(KY + KH + 50)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect x="0" y="0" width="{W}" height="{H}" fill="{BG}"/>'] + out + ["</svg>"]
open(dst, "w").write("\n".join(svg))
shown = {pr for p in pols for pr in spec(p).get("principles") or []}
print(f"{len(pols)} policies, {len(shown)} van de {len(prins)} principles, {len(pers)} perspectieven, "
      f"{len(gates)} quality gates, {len(porder)} stappen, {len(backlog)} in de backlog")
