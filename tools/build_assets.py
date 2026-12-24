"""Builds the SVG assets for the GitHub profile README.

usage: build_assets.py <data.json> <out_dir>

data.json holds the numbers and the lists the graphics are drawn from.
icons.json, next to it, holds the brand icons (Simple Icons, 24x24 paths).
The page has one look in both GitHub themes: a dark console. Chart colours are
the five categorical slots checked against that dark card.
"""
import json
import math
import os
import sys
from html import escape as esc

DATA = json.load(open(sys.argv[1], encoding="utf-8"))
ICONS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "icons.json"), encoding="utf-8"))
OUT = sys.argv[2].rstrip("/")

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
W = 880

PANEL, CARD, LINE = "#0b1220", "#101a2e", "#1d2a45"
INK, SOFT, DIM = "#eaf2ff", "#93a4c3", "#5d6f90"
CYAN, LIME, PINK, AMBER = "#22e3ff", "#b6ff3c", "#ff4fa3", "#ffb224"
SERIES = ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b"]  # validated on PANEL


def svg(height, body, title, style="", defs=""):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">\n'
        '<title>%s</title>\n<defs>%s</defs>\n<style>text{font-family:%s}.m{font-family:%s}%s</style>\n%s\n</svg>\n'
        % (W, height, W, height, esc(title, quote=True), esc(title), defs, SANS, MONO, style, body)
    )


def text(x, y, s, size, fill, weight=400, anchor="start", extra="", mono=False):
    return '<text%s x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (
        ' class="m"' if mono else "", x, y, size, weight, fill, anchor, (" " + extra) if extra else "", esc(s))


# Line glyphs of my own for things that have no brand icon. 24x24, drawn as strokes.
GLYPHS = {
    "flask": "M9 3h6 M10 3v6l-5.2 9.2A1.9 1.9 0 0 0 6.5 21h11a1.9 1.9 0 0 0 1.7-2.8L14 9V3 M7.6 15h8.8",
    "commit": "M2 12h6 M16 12h6 M16 12a4 4 0 1 1-8 0a4 4 0 0 1 8 0z",
    "pr": "M6 7.3v9.4 M8.3 5a2.3 2.3 0 1 1-4.6 0a2.3 2.3 0 0 1 4.6 0z M8.3 19a2.3 2.3 0 1 1-4.6 0a2.3 2.3 0 0 1 4.6 0z M20.3 19a2.3 2.3 0 1 1-4.6 0a2.3 2.3 0 0 1 4.6 0z M18 16.7V10a3 3 0 0 0-3-3h-3.5 M14 4.2L11.2 7L14 9.8",
    "devices": "M3 5h12v8.5H3z M6.5 17h5 M9 13.5V17 M17.5 9h4v10.5h-4z",
    "target": "M21 12a9 9 0 1 1-18 0a9 9 0 0 1 18 0z M15.5 12a3.5 3.5 0 1 1-7 0a3.5 3.5 0 0 1 7 0z M12 1v4 M12 19v4 M1 12h4 M19 12h4",
    "check": "M5 12.5l4.5 4.5L19 7.5",
    "flag": "M5 21V4 M5 4h11l-2.2 4l2.2 4H5",
    "flow": "M3 5h7v5H3z M14 14h7v5h-7z M10 7.5h4.5a3 3 0 0 1 3 3V14 M15.2 11.8l2.3 2.2l2.3-2.2",
    "checklist": "M4 6l1.5 1.5L8 5 M4 12l1.5 1.5L8 11 M4 18l1.5 1.5L8 17 M11 6h9 M11 12h9 M11 18h9",
    "compare": "M10.5 17a6.5 6.5 0 1 1 0-13a6.5 6.5 0 0 1 0 13z M15.2 15.2L21 21 M8 13v-2.5 M10.5 13V8 M13 13v-4",
    "spark": "M11 3l1.9 5.6L18.5 10.5l-5.6 1.9L11 18l-1.9-5.6L3.5 10.5l5.6-1.9z M19 15.5l.8 2.2l2.2.8l-2.2.8l-.8 2.2l-.8-2.2l-2.2-.8l2.2-.8z",
    "chain": "M2.5 9h5.5v6H2.5z M9.3 9h5.4v6H9.3z M16 9h5.5v6H16z M8 12h1.3 M14.7 12H16",
    "chipset": "M7 7h10v10H7z M10 10h4v4h-4z M9.5 7V4 M14.5 7V4 M9.5 20v-3 M14.5 20v-3 M4 9.5h3 M4 14.5h3 M17 9.5h3 M17 14.5h3",
    "camera": "M3 7h12.5v7H3z M15.5 9.2l5.5-2.2v7l-5.5-2.2 M7 14v4.5 M4.5 18.5h8",
    "network": "M14 5a2 2 0 1 1-4 0a2 2 0 0 1 4 0z M7 19a2 2 0 1 1-4 0a2 2 0 0 1 4 0z M21 19a2 2 0 1 1-4 0a2 2 0 0 1 4 0z M12 7v5 M12 12l-5.6 5.4 M12 12l5.6 5.4",
    "card": "M3 6h18v12H3z M3 10h18 M6.5 14.5h4",
    "pulse": "M2.5 12h4.2l2.1-5.5l4 11l2.2-5.5h6.5",
    "package": "M12 3l8 4.5v9L12 21l-8-4.5v-9z M12 12l8-4.5 M12 12v9 M12 12L4 7.5",
}
STAR = "M12 2.8l2.75 5.75l6.3.82l-4.6 4.4l1.15 6.25L12 17l-5.6 3.02l1.15-6.25l-4.6-4.4l6.3-.82z"


def luminance(hex_):
    def chan(v):
        v /= 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hex_[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def readable(hex_, surface):
    """The brand colour when it stands out on the surface, otherwise the text colour."""
    a, b = luminance(hex_), luminance(surface)
    return hex_ if (max(a, b) + 0.05) / (min(a, b) + 0.05) >= 3 else INK


def glyph(name, x, y, size, colour, width=1.7):
    return '<path transform="translate(%.1f %.1f) scale(%.3f)" d="%s" fill="none" stroke="%s" stroke-width="%.2f" stroke-linecap="round" stroke-linejoin="round"/>' % (
        x, y, size / 24.0, GLYPHS[name], colour, width)


def brand(slug, x, y, size, surface):
    icon = ICONS[slug]
    return '<path transform="translate(%.1f %.1f) scale(%.3f)" d="%s" fill="%s"/>' % (x, y, size / 24.0, icon["d"], DATA.get("tints", {}).get(slug) or readable(icon["hex"], surface))


def panel(height):
    return '<rect x="0.5" y="0.5" width="%d" height="%d" rx="14" fill="%s" stroke="%s"/>' % (W - 1, height - 1, PANEL, LINE)


def eyebrow(s, y=34):
    return text(28, y, s, 11, CYAN, 700, extra='letter-spacing="2.2"', mono=True)


def right_rounded(x, y, w, h, r, fill):
    """A bar segment that is square at the baseline side and rounded at the data end."""
    r = min(r, w, h / 2)
    d = "M%.1f %.1f h%.1f a%.1f %.1f 0 0 1 %.1f %.1f v%.1f a%.1f %.1f 0 0 1 -%.1f %.1f h-%.1f z" % (
        x, y, w - r, r, r, r, r, h - 2 * r, r, r, r, r, w - r)
    return '<path d="%s" fill="%s"/>' % (d, fill)


def chip(x, y, label, colour, size=10.5, pad=8, h=20):
    w = len(label) * size * 0.61 + 2 * pad
    return w, (
        '<rect x="%.1f" y="%.1f" width="%.1f" height="%d" rx="5" fill="%s" fill-opacity="0.08" stroke="%s" stroke-opacity="0.55"/>' % (x, y, w, h, colour, colour)
        + text("%.1f" % (x + pad), "%.1f" % (y + h / 2 + size * 0.36), label, size, INK, 500, mono=True)
    )


# ------------------------------------------------------------------------ hero
def hero():
    H = 330
    defs = (
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#060912"/><stop offset="1" stop-color="#0c1730"/></linearGradient>'
        '<linearGradient id="hot" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
        '<radialGradient id="glow" cx="0.86" cy="0.48" r="0.42"><stop offset="0" stop-color="%s" stop-opacity="0.22"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity="0.45"/></linearGradient>'
        '<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#18233d" stroke-width="1"/></pattern>'
        '<clipPath id="round"><rect width="%d" height="%d" rx="16"/></clipPath>'
        % (CYAN, LIME, AMBER, CYAN, CYAN, CYAN, CYAN, W, H)
    )
    style = (
        "@media (prefers-reduced-motion: no-preference){"
        ".sw{animation:spin 6s linear infinite}"
        ".cur{animation:blink 1.1s steps(1) infinite}"
        ".b{animation:blip 3s ease-in-out infinite}"
        ".b2{animation-delay:.5s}.b3{animation-delay:1s}.b4{animation-delay:1.5s}.b5{animation-delay:2s}.b6{animation-delay:2.5s}"
        "@keyframes spin{to{transform:rotate(360deg)}}"
        "@keyframes blink{0%,55%{opacity:1}56%,100%{opacity:0}}"
        "@keyframes blip{0%,100%{opacity:1}50%{opacity:.3}}}"
    )
    out = ['<g clip-path="url(#round)">',
           '<rect width="%d" height="%d" fill="url(#bg)"/>' % (W, H),
           '<rect width="%d" height="%d" fill="url(#grid)" opacity="0.6"/>' % (W, H),
           '<rect width="%d" height="%d" fill="url(#glow)"/>' % (W, H),
           '<rect width="%d" height="46" fill="#060912" opacity="0.7"/>' % W,
           '<line x1="0" y1="46.5" x2="%d" y2="46.5" stroke="%s"/>' % (W, LINE)]
    for i, c in enumerate((PINK, AMBER, LIME)):
        out.append('<circle cx="%d" cy="23" r="5.5" fill="%s"/>' % (28 + i * 18, c))
    prompt = "mahir@release-gate:~$ ./break --target your-system --no-blind-spots"
    out.append(text(88, 27.5, prompt, 12, SOFT, mono=True))
    out.append('<rect class="cur" x="%.1f" y="16" width="7" height="14" fill="%s"/>' % (88 + len(prompt) * 12 * 0.602 + 5, CYAN))
    out.append(text(W - 28, 27.5, "STATUS: HUNTING", 11, LIME, 700, anchor="end", extra='letter-spacing="1.6"', mono=True))
    out.append(text(44, 92, "MAHIR GALORIYA  //  SENIOR QA ENGINEER  //  QA LEAD", 12, CYAN, 700, extra='letter-spacing="2.4"', mono=True))
    out.append(text(44, 144, "I BREAK SYSTEMS", 40, INK, 800, extra='letter-spacing="-0.5"'))
    out.append(text(44, 190, "BEFORE PRODUCTION DOES.", 40, "url(#hot)", 800, extra='letter-spacing="-0.5"'))
    out.append(text(44, 226, "Developer turned system breaker. I find the root cause, not the symptom,", 14.5, SOFT))
    out.append(text(44, 247, "and I leave a gate behind so it never ships twice.", 14.5, SOFT))
    x = 44
    for i, label in enumerate(DATA["hero_tags"]):
        w, markup = chip(x, 276, label, (CYAN, LIME, PINK, AMBER)[i % 4], size=10, pad=9, h=22)
        out.append(markup)
        x += w + 7
    # radar: the layers of a system, swept in turn
    cx, cy, R = 762, 158, 86
    out.append('<g transform="translate(%d %d)">' % (cx, cy))
    for r in (R, R * 0.66, R * 0.33):
        out.append('<circle r="%.1f" fill="none" stroke="%s" stroke-opacity="0.28"/>' % (r, CYAN))
    out.append('<line x1="-%d" y1="0" x2="%d" y2="0" stroke="%s" stroke-opacity="0.18"/><line x1="0" y1="-%d" x2="0" y2="%d" stroke="%s" stroke-opacity="0.18"/>' % (R, R, CYAN, R, R, CYAN))
    out.append('<g class="sw"><path d="M0 0 L%d 0 A%d %d 0 0 0 %.1f %.1f Z" fill="url(#beam)"/><line x1="0" y1="0" x2="%d" y2="0" stroke="%s" stroke-width="1.6"/></g>' % (
        R, R, R, R * 0.7071, -R * 0.7071, R, CYAN))
    blips = [("CODE", -52, -44, LIME), ("API", 20, -58, LIME), ("DATA", 42, -8, AMBER), ("UI", -66, 6, LIME), ("LOAD", -34, 50, AMBER), ("SEC", 26, 44, PINK)]
    for i, (name, bx, by, c) in enumerate(blips):
        out.append('<circle class="b b%d" cx="%d" cy="%d" r="4.2" fill="%s"/>' % (i + 1, bx, by, c))
        out.append(text(bx + 8, by + 3.5, name, 9.5, INK, 700, extra='letter-spacing="0.8"', mono=True))
    out.append('<circle r="3" fill="%s"/>' % CYAN)
    out.append('</g>')
    out.append(text(cx, cy + R + 22, "EVERY LAYER IS A TARGET", 10, DIM, 700, anchor="middle", extra='letter-spacing="1.8"', mono=True))
    out.append('</g>')
    out.append('<rect x="0.5" y="0.5" width="%d" height="%d" rx="16" fill="none" stroke="%s"/>' % (W - 1, H - 1, LINE))
    return svg(H, "\n".join(out), "Mahir Galoriya, Senior QA Engineer and QA lead. I break systems before production does. Developer turned system breaker: root cause analysis, reverse engineering, security and performance testing, automation and CI release gates.", style, defs)


# ----------------------------------------------------------------- credentials
def credentials():
    """Upwork standing and experience, drawn large, above the counters."""
    up, exp = DATA["upwork"], DATA["experience"]
    H, gap, uw = 204, 14, 566
    ex0, ew = uw + gap, W - uw - gap
    green = readable(ICONS["upwork"]["hex"], PANEL)
    defs = '<linearGradient id="warm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (CYAN, LIME)
    style = ("@media (prefers-reduced-motion: no-preference){.ring{animation:ringp 3.2s ease-in-out infinite}"
             "@keyframes ringp{0%,100%{opacity:1}50%{opacity:.5}}}")
    label = lambda cx, s: text("%.1f" % cx, 181, s, 10.5, SOFT, 700, anchor="middle", extra='letter-spacing="1.8"', mono=True)
    out = ['<rect x="0.5" y="0.5" width="%d" height="%d" rx="14" fill="%s" stroke="%s"/>' % (uw - 1, H - 1, PANEL, LINE),
           '<rect x="22" y="0.5" width="%d" height="3" rx="1.5" fill="%s"/>' % (uw - 44, green),
           brand("upwork", 24, 19, 22, PANEL),
           text(55, 35, "UPWORK", 12, INK, 700, extra='letter-spacing="2.6"', mono=True)]
    for x in (246, 394):
        out.append('<line x1="%d" y1="58" x2="%d" y2="%d" stroke="%s"/>' % (x, x, H - 20, LINE))
    gy = 90
    # the badge
    cx = 24 + 111
    pts = " ".join("%.1f,%.1f" % (cx + 31 * math.cos(math.radians(a)), gy + 31 * math.sin(math.radians(a))) for a in range(-90, 270, 60))
    out.append('<polygon points="%s" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (pts, PINK, PINK))
    out.append('<path transform="translate(%.1f %.1f) scale(1.15)" d="%s" fill="%s"/>' % (cx - 13.8, gy - 13.8, STAR, PINK))
    out.append(text("%.1f" % cx, 159, up["badge"], 24, INK, 800, anchor="middle", extra='letter-spacing="0.3"'))
    out.append(label(cx, "TALENT BADGE"))
    # job success: a full ring
    cx = 246 + 74
    out.append('<circle cx="%d" cy="%d" r="27" fill="none" stroke="%s" stroke-width="7"/>' % (cx, gy, LINE))
    out.append('<circle class="ring" cx="%d" cy="%d" r="27" fill="none" stroke="%s" stroke-width="7"/>' % (cx, gy, green))
    out.append(glyph("check", cx - 12, gy - 12, 24, green, 2.4))
    out.append(text(cx, 160, up["success"], 34, green, 800, anchor="middle", extra='letter-spacing="-0.8"'))
    out.append(label(cx, "JOB SUCCESS"))
    # hours: a clock face
    cx = 394 + 74
    out.append('<circle cx="%d" cy="%d" r="27" fill="%s" fill-opacity="0.08" stroke="%s" stroke-width="2"/>' % (cx, gy, CYAN, CYAN))
    for a in range(0, 360, 30):
        r1, r2 = (20, 24) if a % 90 == 0 else (22, 24)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-opacity="0.7" stroke-width="1.4"/>' % (cx + r1 * ca, gy + r1 * sa, cx + r2 * ca, gy + r2 * sa, CYAN))
    out.append('<path d="M%d %d v-15 M%d %d l10 6" fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round"/><circle cx="%d" cy="%d" r="2.6" fill="%s"/>' % (cx, gy, cx, gy, CYAN, cx, gy, CYAN))
    out.append(text(cx, 160, up["hours"], 34, CYAN, 800, anchor="middle", extra='letter-spacing="-0.8"'))
    out.append(label(cx, "HOURS WORKED"))
    # experience
    out.append('<rect x="%.1f" y="0.5" width="%d" height="%d" rx="14" fill="%s" stroke="%s"/>' % (ex0 + 0.5, ew - 1, H - 1, PANEL, LINE))
    out.append('<rect x="%d" y="0.5" width="%d" height="3" rx="1.5" fill="url(#warm)"/>' % (ex0 + 22, ew - 44))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (ex0 + 22, H / 2, ex0 + ew - 22, H / 2, LINE))
    for i, e in enumerate(exp):
        cy = 53 + i * 100
        out.append(text(ex0 + 26, cy + 21, e["value"], 60, "url(#warm)", 800, extra='letter-spacing="-1.5"'))
        out.append(text(ex0 + 152, cy + 1, e["label"][0], 17, INK, 800, extra='letter-spacing="1"'))
        out.append(text(ex0 + 152, cy + 21, e["label"][1], 12, SOFT, 700, extra='letter-spacing="1.8"', mono=True))
    return svg(H, "\n".join(out), "Upwork: %s badge, %s Job Success, %s hours worked. %s." % (
        up["badge"].title(), up["success"], up["hours"], ". ".join("%s %s" % (e["value"], " ".join(e["label"]).lower()) for e in exp)), style, defs)


# ----------------------------------------------------------------------- stats
def stats():
    """The three career counters. Each card carries a small drawing of the thing it counts."""
    big = DATA["counters"]
    gap = 14
    bw, bh = (W - gap * (len(big) - 1)) / len(big), 190
    colours = (CYAN, LIME, PINK)
    style = ("@media (prefers-reduced-motion: no-preference){.pl{animation:pl 2.6s ease-in-out infinite}"
             "@keyframes pl{0%,100%{opacity:1}50%{opacity:.35}}}")
    small = lambda x, y, s, col, anchor="middle": text("%.1f" % x, y, s, 9.5, col, 700, anchor=anchor, extra='letter-spacing="1.2"', mono=True)
    out = []
    for i, c in enumerate(big):
        x, col = i * (bw + gap), colours[i % 3]
        x0, x1 = x + 24, x + bw - 24
        out.append('<rect x="%.1f" y="0.5" width="%.1f" height="%d" rx="14" fill="%s" stroke="%s"/>' % (x + 0.5, bw - 1, bh - 1, PANEL, LINE))
        out.append('<rect x="%.1f" y="0.5" width="%.1f" height="3" rx="1.5" fill="%s"/>' % (x + 22, bw - 44, col))
        out.append(glyph(c["glyph"], x + 22, 20, 20, col))
        out.append(text("%.1f" % (x + 52), 35, c["label"], 11.5, SOFT, 700, extra='letter-spacing="1.8"', mono=True))
        if c["motif"] == "checks":      # a wall of passed checks
            cols, rows, cell = 16, 3, 11
            px = (x1 - x0 - cell) / (cols - 1)
            for r in range(rows):
                for k in range(cols):
                    last = r == rows - 1 and k == cols - 1
                    out.append('<g%s transform="translate(%.1f %d)"><rect width="11" height="11" rx="3" fill="%s" fill-opacity="0.13" stroke="%s" stroke-opacity="0.5"/>'
                               '<path d="M2.7 5.8l1.9 1.9l3.7-4.1" fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
                               % (' class="pl"' if last else "", x0 + k * px, 60 + r * 16, col, col, col))
        elif c["motif"] == "history":   # a commit history with one branch, ending at HEAD
            y, by, n = 96, 70, 13
            px = (x1 - x0 - 8) / (n - 1)
            out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-opacity="0.45" stroke-width="2"/>' % (x0, y, x1 - 8, y, col))
            a, b = x0 + 2 * px, x0 + 6 * px
            out.append('<path d="M%.1f %d C%.1f %d %.1f %d %.1f %d H%.1f C%.1f %d %.1f %d %.1f %d" fill="none" stroke="%s" stroke-opacity="0.45" stroke-width="2"/>' % (
                a, y, a + px * 0.55, y, a + px * 0.45, by, a + px, by, b - px, b - px * 0.45, by, b - px * 0.55, y, b, y, col))
            for k in (3, 4, 5):
                out.append('<circle cx="%.1f" cy="%d" r="3.6" fill="%s" stroke="%s" stroke-width="2"/>' % (x0 + k * px, by, PANEL, col))
            for k in range(n - 1):
                out.append('<circle cx="%.1f" cy="%d" r="3.6" fill="%s" stroke="%s" stroke-width="2"/>' % (x0 + k * px, y, PANEL, col))
            out.append('<circle class="pl" cx="%.1f" cy="%d" r="6" fill="%s"/>' % (x1 - 8, y, col))
            out.append(small(x1 - 2, y - 14, "HEAD", col, "end"))
        else:                           # a branch that is opened, reviewed and merged back
            y, by = 92, 64
            fx, mx = x0 + 30, x1 - 34
            out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-opacity="0.45" stroke-width="2"/>' % (x0, y, x1, y, col))
            out.append('<path d="M%.1f %d C%.1f %d %.1f %d %.1f %d H%.1f C%.1f %d %.1f %d %.1f %d" fill="none" stroke="%s" stroke-width="2"/>' % (
                fx, y, fx + 20, y, fx + 14, by, fx + 36, by, mx - 36, mx - 14, by, mx - 20, y, mx, y, col))
            out.append('<circle cx="%.1f" cy="%d" r="3.6" fill="%s" stroke="%s" stroke-width="2"/>' % (fx, y, PANEL, col))
            mid = (fx + mx) / 2
            for bx in (fx + 50, mid, mx - 50):
                out.append('<circle cx="%.1f" cy="%d" r="3.6" fill="%s" stroke="%s" stroke-width="2"/>' % (bx, by, PANEL, col))
            out.append('<circle class="pl" cx="%.1f" cy="%d" r="7" fill="%s"/>' % (mx, y, col))
            out.append('<path d="M%.1f %.1f l2.2 2.2l4-4.4" fill="none" stroke="%s" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>' % (mx - 3.2, y + 0.2, PANEL))
            out.append(small(fx, y + 18, "OPEN", SOFT))
            out.append(small(mid, by - 10, "REVIEW", SOFT))
            out.append(small(mx, y + 18, "MERGED", col))
        out.append(text("%.1f" % (x + 22), 172, c["value"], 46, col, 800, extra='letter-spacing="-1.2"'))
    H = bh + 30
    out.append(text(W / 2, H - 8, DATA["counters_note"], 11.5, DIM, anchor="middle"))
    return svg(H, "\n".join(out), "; ".join("%s %s" % (c["value"], c["label"].lower()) for c in big) + ". " + DATA["counters_note"], style)


# ------------------------------------------------------------------ leadership
def leadership():
    L = DATA["leadership"]
    accents = (CYAN, LIME, AMBER, PINK)
    defs = '<linearGradient id="lead" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (CYAN, LIME)
    style = ("@media (prefers-reduced-motion: no-preference){.w{animation:wv 4s ease-in-out infinite}"
             + "".join(".w%d{animation-delay:%.2fs}" % (k, k * 0.25) for k in range(1, 15))
             + "@keyframes wv{0%,100%{opacity:1}50%{opacity:.4}}}")
    out = [eyebrow(L["eyebrow"]),
           text(28, 68, L["title"], 26, INK, 800, extra='letter-spacing="-0.3"'),
           text(28, 91, L["sub"], 13.5, SOFT)]
    # the team: one dot for each engineer
    tx, ty, tw, th = 28, 112, 268, 180
    out.append('<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="%s" stroke="%s"/>' % (tx, ty, tw, th, CARD, LINE))
    out.append(text(tx + 18, ty + 66, str(L["team"]), 66, "url(#lead)", 800, extra='letter-spacing="-2"'))
    out.append(text(tx + 108, ty + 42, L["team_label"][0], 14.5, INK, 800, extra='letter-spacing="0.8"'))
    out.append(text(tx + 108, ty + 62, L["team_label"][1], 10.5, SOFT, 700, extra='letter-spacing="1.4"', mono=True))
    cols = 15
    rows = L["team"] // cols
    px = (tw - 40 - 8) / (cols - 1.0)
    for r in range(rows):
        for k in range(cols):
            out.append('<circle class="w w%d" cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (k, tx + 24 + k * px, ty + 96 + r * 13.2, CYAN))
    # what I set up
    gx, gw, gh, gg = 310, 265, 84, 12
    for i, p in enumerate(L["pillars"]):
        x, y, col = gx + (i % 2) * (gw + gg), ty + (i // 2) * (gh + gg), accents[i % 4]
        out.append('<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="%s" stroke="%s"/>' % (x, y, gw, gh, CARD, LINE))
        out.append('<rect x="%d" y="%d" width="36" height="36" rx="9" fill="%s" fill-opacity="0.1" stroke="%s" stroke-opacity="0.5"/>' % (x + 14, y + 24, col, col))
        out.append(glyph(p["glyph"], x + 22, y + 32, 20, col))
        out.append(text(x + 62, y + 39, p["title"], 12, INK, 700, extra='letter-spacing="0.7"', mono=True))
        out.append(text(x + 62, y + 58, p["line"], 11.5, SOFT))
    # where
    dy = ty + th + 20
    out.append(text(28, dy + 10, "DOMAINS", 11, DIM, 700, extra='letter-spacing="2.2"', mono=True))
    n = len(L["domains"])
    dw, dh = (W - 56 - 10 * (n - 1)) / float(n), 76
    for i, dmn in enumerate(L["domains"]):
        x, y, col = 28 + i * (dw + 10), dy + 22, accents[i % 4]
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="10" fill="%s" stroke="%s"/>' % (x, y, dw, dh, CARD, LINE))
        out.append(glyph(dmn["glyph"], x + dw / 2 - 13, y + 13, 26, col))
        out.append(text("%.1f" % (x + dw / 2), y + 60, dmn["name"], 11.5, INK, 600, anchor="middle"))
    H = dy + 22 + dh + 26
    return svg(H, panel(H) + "\n" + "\n".join(out),
               "%s %s Led a team of %d QA engineers. %s. Domains: %s." % (
                   L["title"].capitalize(), L["sub"], L["team"],
                   ". ".join("%s: %s" % (p["title"].capitalize(), p["line"].lower()) for p in L["pillars"]),
                   ", ".join(x["name"] for x in L["domains"])), style, defs)


# --------------------------------------------------------------------- arsenal
def arsenal():
    rows = DATA["arsenal"]
    cols, gap, x0, y0 = 8, 8, 28, 104
    tw, th, label_h, row_gap = (W - 2 * x0 - gap * (cols - 1)) / cols, 78, 20, 14
    H = y0 + len(rows) * (label_h + th + row_gap) - row_gap + 26
    accents = (CYAN, LIME, PINK, AMBER)
    out = [panel(H), eyebrow("ARSENAL")]
    out.append(text(28, 64, "THE TOOLS I BREAK THINGS WITH.", 22, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "Every one of them earns its place in the pipeline below.", 12.5, SOFT))
    for r, row in enumerate(rows):
        y = y0 + r * (label_h + th + row_gap)
        a = accents[r % len(accents)]
        out.append('<rect x="%d" y="%.1f" width="3" height="10" rx="1.5" fill="%s"/>' % (x0, y + 1, a))
        out.append(text(x0 + 10, y + 10, row["label"], 10.5, SOFT, 700, extra='letter-spacing="1.8"', mono=True))
        for c, item in enumerate(row["icons"]):
            x, ty = x0 + c * (tw + gap), y + label_h
            out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" rx="10" fill="%s" stroke="%s"/>' % (x, ty, tw, th, CARD, LINE))
            if item in ICONS:
                out.append(brand(item, x + tw / 2 - 15, ty + 13, 30, CARD))
                name = ICONS[item]["name"]
            else:
                g, name = DATA["glyph_tiles"][item]
                out.append(glyph(g, x + tw / 2 - 15, ty + 13, 30, INK, 1.5))
            name = DATA.get("short_names", {}).get(name, name)
            out.append(text("%.1f" % (x + tw / 2), "%.1f" % (ty + 64), name, 11, INK, 600, anchor="middle"))
    names = []
    for row in rows:
        names.append("%s: %s" % (row["label"].title(), ", ".join(ICONS[i]["name"] if i in ICONS else DATA["glyph_tiles"][i][1] for i in row["icons"])))
    return svg(H, "\n".join(out), "Tools. " + ". ".join(names))


# -------------------------------------------------------------------- security
def security():
    targets = DATA["attack"]
    cols, gap, x0, y0 = 3, 14, 28, 104
    tw, th = (W - 2 * x0 - gap * (cols - 1)) / cols, 66
    rows = (len(targets) + cols - 1) // cols
    chips_y = y0 + rows * th + (rows - 1) * gap + 18
    H = chips_y + 22 + 26
    style = ("@media (prefers-reduced-motion: no-preference){.t{animation:lock 4.8s ease-in-out infinite}%s"
             "@keyframes lock{0%%,100%%{opacity:1}50%%{opacity:.35}}}" % "".join(".t%d{animation-delay:%.1fs}" % (i + 1, i * 0.8) for i in range(len(targets))))
    out = [panel(H), eyebrow("SECURITY")]
    out.append(text(28, 64, "I ATTACK IT FIRST.", 22, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "A hidden button is not a permission.", 12.5, SOFT))
    for i, t in enumerate(targets):
        r, c = divmod(i, cols)
        x, y = x0 + c * (tw + gap), y0 + r * (th + gap)
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="12" fill="%s" stroke="%s"/>' % (x, y, tw, th, CARD, LINE))
        out.append('<g class="t t%d">%s</g>' % (i + 1, glyph("target", x + 16, y + 19, 28, PINK, 1.5)))
        out.append(text("%.1f" % (x + 58), y + 29, t["name"], 13, INK, 800, extra='letter-spacing="0.5"'))
        out.append(text("%.1f" % (x + 58), y + 47, t["line"], 11.5, SOFT))
    out.append(text(x0, chips_y + 14.5, "WEAPONS", 10.5, DIM, 700, extra='letter-spacing="1.8"', mono=True))
    tx = x0 + 76
    for label in DATA["attack_tools"]:
        w, markup = chip(tx, chips_y, label, PINK)
        out.append(markup)
        tx += w + 6
    return svg(H, "\n".join(out), "Security targets: " + "; ".join("%s (%s)" % (t["name"].title(), t["line"]) for t in targets)
               + ". Tools: " + ", ".join(DATA["attack_tools"]) + ".", style)


# ------------------------------------------------------------------------ load
def load():
    m = DATA["load_test"]
    gap, x0, y0 = 14, 28, 104
    tw, th = (W - 2 * x0 - gap * (len(m) - 1)) / len(m), 78
    bar_y = y0 + th + 40
    H = bar_y + 14 + 44 + 22 + 26
    out = [panel(H), eyebrow("PERFORMANCE")]
    out.append(text(28, 64, "P95 OR IT'S A GUESS.", 22, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "The load test that ships in my public framework. A slow build fails like a broken one.", 12.5, SOFT))
    for i, item in enumerate(m):
        x = x0 + i * (tw + gap)
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="12" fill="%s" stroke="%s"/>' % (x, y0, tw, th, CARD, LINE))
        out.append(text("%.1f" % (x + 18), y0 + 40, item["value"], 28, AMBER, 800, extra='letter-spacing="-0.6"'))
        out.append(text("%.1f" % (x + 18), y0 + 61, item["label"], 12, SOFT))
    # a schematic of the gate, not a measurement: where the build passes and where it fails
    bw = W - 2 * x0
    cut = x0 + bw * 0.62
    out.append(text(x0, bar_y - 10, "BUILD PASSES", 10.5, LIME, 700, extra='letter-spacing="1.8"', mono=True))
    out.append(text(W - x0, bar_y - 10, "BUILD FAILS", 10.5, PINK, 700, anchor="end", extra='letter-spacing="1.8"', mono=True))
    out.append('<rect x="%d" y="%d" width="%.1f" height="14" rx="7" fill="%s" fill-opacity="0.85"/>' % (x0, bar_y, cut - x0 - 3, LIME))
    out.append('<rect x="%.1f" y="%d" width="%.1f" height="14" rx="7" fill="%s" fill-opacity="0.85"/>' % (cut + 3, bar_y, x0 + bw - cut - 3, PINK))
    out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (cut, bar_y - 8, cut, bar_y + 22, INK))
    out.append(text(cut, bar_y + 38, "p95 limit", 11.5, INK, 700, anchor="middle"))
    chips_y = bar_y + 14 + 44
    out.append(text(x0, chips_y + 14.5, "WEAPONS", 10.5, DIM, 700, extra='letter-spacing="1.8"', mono=True))
    tx = x0 + 76
    for label in DATA["load_tools"]:
        w, markup = chip(tx, chips_y, label, AMBER)
        out.append(markup)
        tx += w + 6
    return svg(H, "\n".join(out), "Performance. The load test in my public framework: " + ", ".join("%s %s" % (i["value"], i["label"]) for i in m)
               + ". The build fails when the p95 limit is missed. Tools: " + ", ".join(DATA["load_tools"]) + ".")


# -------------------------------------------------------------------- pipeline
def pipeline():
    gates = DATA["gates"]
    cols, gap, x0, y0 = 3, 14, 28, 104
    cw, ch = (W - 2 * x0 - gap * (cols - 1)) / cols, 138
    rows = (len(gates) + cols - 1) // cols
    H = y0 + rows * ch + (rows - 1) * gap + 28
    accents = (CYAN, LIME, PINK)
    style = (
        "@media (prefers-reduced-motion: no-preference){.s{animation:scan %ds linear infinite}"
        "%s@keyframes scan{0%%,9%%{opacity:1}10%%,100%%{opacity:.35}}}"
        % (len(gates), "".join(".s%d{animation-delay:%ds}" % (i + 1, i) for i in range(len(gates))))
    )
    out = [panel(H), eyebrow("COMMIT  >  PRODUCTION")]
    out.append(text(28, 64, "%d GATES. ZERO BLIND SPOTS." % len(gates), 22, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "Every layer of the system gets attacked before a release gets my sign-off.", 12.5, SOFT))
    for i, g in enumerate(gates):
        r, c = divmod(i, cols)
        x, y = x0 + c * (cw + gap), y0 + r * (ch + gap)
        a = accents[r % len(accents)]
        out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="12" fill="%s" stroke="%s"/>' % (x, y, cw, ch, CARD, LINE))
        out.append('<line class="s s%d" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % (i + 1, x + 16, y + 1.2, x + cw - 16, y + 1.2, a))
        out.append(text("%.1f" % (x + 16), y + 33, "%02d" % (i + 1), 12.5, a, 700, mono=True))
        out.append(text("%.1f" % (x + 42), y + 33.5, g["name"], 15, INK, 800, extra='letter-spacing="0.6"'))
        out.append(text("%.1f" % (x + 16), y + 54, g["line"], 12, SOFT))
        tx, ty = x + 16, y + 70
        for label in g["tools"]:
            w, markup = chip(tx, ty, label, a)
            if tx + w > x + cw - 14 and tx > x + 16:
                tx, ty = x + 16, ty + 26
                w, markup = chip(tx, ty, label, a)
            out.append(markup)
            tx += w + 6
        if c < cols - 1 and i < len(gates) - 1:
            ax, ay = x + cw + gap / 2, y + ch / 2
            out.append('<path d="M%.1f %.1f l5 5 l-5 5" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>' % (ax - 2.5, ay - 5, DIM))
    return svg(H, "\n".join(out), "%d gates from commit to production, each with its tools: %s" % (
        len(gates), "; ".join("%s (%s)" % (g["name"].title(), ", ".join(g["tools"])) for g in gates)), style)


# ------------------------------------------------------------------ root cause
def rca():
    steps = DATA["rca_steps"]
    bw, bh, sx, sy, x0, y0 = 158, 76, 166, 30, 28, 104
    H = y0 + sy * (len(steps) - 1) + bh + 30
    colours = [CYAN, CYAN, CYAN, PINK, LIME]
    style = ("@media (prefers-reduced-motion: no-preference){.g{animation:hold 2.6s ease-in-out infinite}"
             "@keyframes hold{0%,100%{stroke-opacity:1}50%{stroke-opacity:.35}}}")
    out = [panel(H), eyebrow("ROOT CAUSE ANALYSIS")]
    out.append(text(28, 64, "ROOT CAUSE OR IT DIDN'T HAPPEN.", 22, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "Five steps down, every time. A bug is not closed until the last one exists.", 12.5, SOFT))
    out.append(text(W - 28, 128, "Most bug reports stop at step 1.", 14, SOFT, 500, anchor="end"))
    out.append(text(W - 28, 150, "Mine end at step 5.", 14, INK, 800, anchor="end"))
    pts = []
    for i in range(len(steps)):
        pts.append((x0 + i * sx + bw / 2, y0 + i * sy + bh / 2))
    out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="3 5"/>' % (" ".join("%.1f,%.1f" % p for p in pts), DIM))
    for i, s in enumerate(steps):
        x, y, c = x0 + i * sx, y0 + i * sy, colours[i]
        last = i == len(steps) - 1
        out.append('<rect%s x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            ' class="g"' if last else "", x, y, bw, bh, CARD, c if i >= 3 else LINE, "1.8" if i >= 3 else "1"))
        out.append(text(x + 14, y + 25, "%d" % (i + 1), 12.5, c, 700, mono=True))
        out.append(text(x + 30, y + 25.5, s["name"], 13, INK, 800, extra='letter-spacing="0.6"'))
        out.append(text(x + 14, y + 46, s["lines"][0], 11.5, SOFT))
        out.append(text(x + 14, y + 62, s["lines"][1], 11.5, SOFT))
    out.append(text(28, H - 22, "SURFACE", 10, DIM, 700, extra='letter-spacing="1.8"', mono=True))
    out.append('<path d="M92 %d h78 m-6 -4 l6 4 l-6 4" fill="none" stroke="%s" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>' % (H - 25.5, DIM))
    out.append(text(180, H - 22, "ROOT", 10, DIM, 700, extra='letter-spacing="1.8"', mono=True))
    return svg(H, "\n".join(out), "Root cause analysis in five steps: " + ", ".join("%s (%s %s)" % (s["name"].title(), s["lines"][0], s["lines"][1]) for s in steps), style)


# ------------------------------------------------- stacked bars: tests by area
def tests():
    suites, areas = DATA["suites"], DATA["areas"]
    total = sum(sum(s["counts"]) for s in suites)
    H = 418
    left, right, top = 176, 60, 152
    plot_w = W - left - right
    axis_max = 60
    px = plot_w / axis_max
    row_h, bar_h = 54, 22
    out = [panel(H), eyebrow("PUBLIC PROOF")]
    out.append(text(28, 64, "%d OF THEM ARE PUBLIC. RUN THEM." % total, 20, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "Three open suites against three live products, by area", 12.5, SOFT))
    lx = 28
    for i, a in enumerate(areas):
        out.append('<rect x="%.1f" y="106" width="12" height="12" rx="3" fill="%s"/>' % (lx, SERIES[i]))
        out.append(text(lx + 18, 116.5, a, 12, SOFT))
        lx += 18 + len(a) * 6.35 + 20
    base_y = top + row_h * len(suites)
    for v in range(0, axis_max + 1, 10):
        x = left + v * px
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1"/>' % (x, top - 6, x, base_y, LINE))
        out.append(text(x, base_y + 18, str(v), 11.5, SOFT, anchor="middle"))
    out.append(text(left + plot_w, base_y + 38, "tests", 11.5, SOFT, anchor="end"))
    for r, s in enumerate(suites):
        y = top + r * row_h + (row_h - bar_h) / 2
        out.append(text(28, y + 10, s["name"], 13.5, INK, 700))
        out.append(text(28, y + 26, s["design"], 11.5, SOFT))
        x = left
        last = max(i for i, c in enumerate(s["counts"]) if c)
        for i, c in enumerate(s["counts"]):
            if not c:
                continue
            w = c * px - 2  # 2px surface gap between segments
            if i == last:
                out.append(right_rounded(x, y, w, bar_h, 4, SERIES[i]))
            else:
                out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s"/>' % (x, y, w, bar_h, SERIES[i]))
            if w >= 16:
                out.append(text(x + w / 2, y + 15.5, str(c), 11.5, "#ffffff", 700, anchor="middle"))
            x += c * px
        out.append(text(x + 8, y + 15.5, str(sum(s["counts"])), 13, INK, 800))
    run = DATA["last_run"]
    passed, skipped, failed = (sum(r[i] for r in run["suites"]) for i in (1, 2, 3))
    py = base_y + 56
    out.append('<line x1="28" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (py - 12, W - 28, py - 12, LINE))
    out.append(text(28, py + 15, "LAST LIVE RUN", 10.5, DIM, 700, extra='letter-spacing="1.8"', mono=True))
    tx = 152
    for label, colour in (("%d PASSED" % passed, LIME), ("%d SKIPPED" % skipped, AMBER), ("%d FAILED" % failed, PINK)):
        w, markup = chip(tx, py, label, colour)
        out.append(markup)
        tx += w + 6
    out.append(text(W - 28, py + 14.5, run["date"], 12, SOFT, anchor="end"))
    return svg(H, "\n".join(out), "Stacked bar chart: automated tests in three public suites by area, %d in total. Last live run on %s: %d passed, %d skipped, %d failed." % (total, run["date"], passed, skipped, failed))



files = {
    "hero.svg": hero(),
    "credentials.svg": credentials(),
    "stats.svg": stats(),
    "leadership.svg": leadership(),
    "arsenal.svg": arsenal(),
    "pipeline.svg": pipeline(),
    "rca.svg": rca(),
    "security.svg": security(),
    "load.svg": load(),
    "tests.svg": tests(),
}
for name, content in files.items():
    open("%s/%s" % (OUT, name), "w", encoding="utf-8").write(content)
    print("wrote %-16s %5d bytes" % (name, len(content)))
