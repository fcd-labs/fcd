"""Genereert de plaat "Platen van FCD" uit fcd/platen.fcd.yaml. Gebruik: python3 generators/fcd_platen.py fcd/platen.fcd.yaml public/platen/platen-fcd.svg"""
import sys
from xml.sax.saxutils import escape

import yaml

FONT = "Inter, Segoe UI, Helvetica, Arial, sans-serif"
INK, MUTED, BG = "#1F2937", "#5B6472", "#F4F6F8"


def text(x, y, s, size=16, weight=400, fill=INK, anchor="start"):
    return (f"<text x='{x}' y='{y}' font-family='{FONT}' font-size='{size}' font-weight='{weight}' "
            f"fill='{fill}' text-anchor='{anchor}'>{escape(s)}</text>")


def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur] if cur else lines


def card(x, y, w, h, p, makers, dashed=False):
    c = makers[p["maker"]]["color"]
    out = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='16' fill='#FFFFFF' stroke='{c}' stroke-width='2.5'"
           + (" stroke-dasharray='9 6'" if dashed else "") + "/>",
           f"<rect x='{x}' y='{y}' width='{w}' height='10' rx='5' fill='{c}'/>",
           f"<circle cx='{x + 34}' cy='{y + 50}' r='20' fill='{c}'/>",
           text(x + 34, y + 57, str(p["nr"]), 20, 700, "#FFFFFF", "middle")]
    for i, line in enumerate(wrap(p["name"], 22)):
        out.append(text(x + 66, y + 50 + i * 26, line, 21, 700, c))
    out.append(text(x + 24, y + 122, p["question"], 18, 700, INK))
    for i, line in enumerate(wrap(p["text"], 34)):
        out.append(text(x + 24, y + 150 + i * 22, line, 16, 400, MUTED))
    m = makers[p["maker"]]["label"]
    bw = 16 + len(m) * 8.2
    out += [f"<rect x='{x + 24}' y='{y + h - 44}' width='{bw}' height='26' rx='13' fill='{c}1A' stroke='{c}' stroke-width='1.5'/>",
            text(x + 24 + bw / 2, y + h - 26, m, 13, 700, c, "middle")]
    return "".join(out)


def arrow(x1, y1, x2, y2):
    return (f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{MUTED}' stroke-width='2.5' marker-end='url(#pijl)'/>")


def main(src, dst):
    d = yaml.safe_load(open(src, encoding="utf-8"))
    md, s = d["metadata"], d["spec"]
    W, H = 1600, 1140
    cw, ch, gap = 400, 230, 80
    x0, y1, y2 = 120, 230, 540
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         "<defs><marker id='pijl' markerWidth='10' markerHeight='10' refX='9' refY='5' orient='auto'>"
         f"<path d='M0,0 L10,5 L0,10 z' fill='{MUTED}'/></marker></defs>",
         f"<rect width='{W}' height='{H}' fill='{BG}'/>",
         text(60, 80, md["title"], 40, 700),
         text(60, 120, s["subtitle"], 20, 400, MUTED),
         text(60, 190, "DE ROUTE", 15, 700, MUTED)]
    route = s["route"]
    pos = []
    for i, p in enumerate(route):
        row, col = divmod(i, 3)
        x = x0 + col * (cw + gap)
        y = y1 if row == 0 else y2
        pos.append((x, y))
        o.append(card(x, y, cw, ch, p, s["makers"]))
    for i in range(len(pos) - 1):
        (xa, ya), (xb, yb) = pos[i], pos[i + 1]
        if ya == yb:
            o.append(arrow(xa + cw + 8, ya + ch / 2, xb - 8, yb + ch / 2))
        else:
            mid = ya + ch + (yb - ya - ch) / 2
            o.append(f"<path d='M{xa + cw / 2},{ya + ch + 8} L{xa + cw / 2},{mid} L{xb + cw / 2},{mid} L{xb + cw / 2},{yb - 8}' "
                     f"fill='none' stroke='{MUTED}' stroke-width='2.5' marker-end='url(#pijl)'/>")
    ry = 830
    o.append(text(60, ry - 20, "NASLAG", 15, 700, MUTED))
    for p in s["reference"]:
        o.append(card(x0, ry, cw, ch, p, s["makers"], dashed=True))
    lx = x0 + cw + gap
    o.append(text(lx, ry + 10, "AFSPRAKEN", 15, 700, MUTED))
    ly = ry + 44
    for r in s["rules"]:
        for j, line in enumerate(wrap(r, 90)):
            o.append(text(lx + (0 if j == 0 else 14), ly, ("• " if j == 0 else "") + line, 16, 400, INK))
            ly += 22
        ly += 12
    lgx = W - 360
    o.append(text(lgx, 80, "WIE MAAKT DE PLAAT", 15, 700, MUTED))
    for i, (k, m) in enumerate(s["makers"].items()):
        o.append(f"<rect x='{lgx}' y='{98 + i * 30}' width='18' height='18' rx='4' fill='{m['color']}'/>")
        o.append(text(lgx + 28, 113 + i * 30, m["label"], 16))
    o.append(text(W - 40, H - 20, f"{md['name']}  ·  {md['version']}  ·  {md['status']}  ·  {md['date']}  ·  bron: fcd/platen.fcd.yaml", 12, 400, MUTED, "end"))
    o.append("</svg>")
    open(dst, "w", encoding="utf-8").write("".join(o))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
