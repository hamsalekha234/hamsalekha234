"""Editable source for the hero artwork. Change the values below, then run: python design/build.py"""
from pathlib import Path
NAME = "Boya Hamsalekha"
TITLE = "SDE-1 Intern and Computer Science Student"
LINE = "Web apps and AI-powered products"
PLACE = "Bengaluru, India"
BG, INK, SOFT, A, B, DEEP = "#141a33", "#f3f5ff", "#b9c2ee", "#8ea2ff", "#ffb454", "#38448a"
OUT = Path(__file__).resolve().parent.parent / "assets"
MONO = ("M-92 -70V70 M-92 -70H-52C-8 -70 -8 0 -52 0H-92 M-52 0C0 0 0 70 -52 70H-92 "
        "M28 -70V70 M100 -70V70 M28 0H100")

def monogram(x, y, s, move):
    path = lambda dx, c: f'<path d="{MONO}" transform="translate({dx} {dx})" stroke="{c}"/>'
    depth = "".join(path(i, DEEP) for i in range(14, 0, -2))
    orbit = lambda rot, col, r, delay: (
        f'<g transform="rotate({rot})"><ellipse rx="165" ry="58" fill="none" stroke="{col}" stroke-opacity=".35"/>'
        + (f'<circle r="{r}" fill="{col}"><animateMotion dur="6s" begin="{delay}s" repeatCount="indefinite" '
           f'path="M165 0A165 58 0 1 1 -165 0A165 58 0 1 1 165 0"/></circle>' if move
           else f'<circle cx="165" r="{r}" fill="{col}"/>') + '</g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="180" fill="url(#glow)"/>'
            f'{orbit(-20, A, 7, 0)}{orbit(38, B, 5, -3)}'
            f'<g class="float" fill="none" stroke-width="24" stroke-linecap="round" stroke-linejoin="round">'
            f'{depth}{path(0, "url(#face)")}</g></g>')

def text(x, y, s, size, fill, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>'

def hero(mobile, move):
    w, h = (600, 640) if mobile else (1200, 400)
    if mobile:
        body = (monogram(300, 205, 1.15, move) + text(300, 470, NAME, 52, INK, 800, "middle")
                + text(300, 522, TITLE, 25, B, 600, "middle") + text(300, 568, LINE, 25, SOFT, 400, "middle")
                + text(300, 606, PLACE, 23, SOFT, 400, "middle"))
    else:
        body = (text(72, 155, NAME, 66, INK, 800) + text(72, 213, TITLE, 29, B, 600)
                + text(72, 268, LINE, 27, SOFT) + text(72, 312, PLACE, 23, SOFT)
                + monogram(950, 200, 1.0, move))
    css = ("@keyframes f{0%,100%{transform:translateY(-6px)}50%{transform:translateY(6px)}}"
           ".float{animation:f 6s ease-in-out infinite}"
           "@media (prefers-reduced-motion:reduce){.float{animation:none}}") if move else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" role="img" aria-label="{NAME}, {TITLE}">'
            f'<style>{css}</style><defs><radialGradient id="glow"><stop stop-color="{A}" stop-opacity=".3"/>'
            f'<stop offset="1" stop-color="{A}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="face" gradientUnits="userSpaceOnUse" x1="-92" y1="-70" x2="100" y2="70">'
            f'<stop stop-color="#fff"/><stop offset="1" stop-color="{A}"/></linearGradient></defs>'
            f'<rect width="{w}" height="{h}" rx="24" fill="{BG}"/>{body}</svg>')

OUT.mkdir(exist_ok=True)
for mobile in (False, True):
    for move in (True, False):
        name = f"hero-{'mobile' if mobile else 'desktop'}{'' if move else '-static'}.svg"
        (OUT / name).write_text(hero(mobile, move), encoding="utf-8")
