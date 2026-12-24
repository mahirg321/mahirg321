"""Builds the SVG assets for the GitHub profile README.

usage: build_assets.py <data.json> <out_dir>

data.json holds the real numbers (test counts per suite and area, the last live
run, bytes per language) and the gates of the pipeline with their tools. The
page has one look in both GitHub themes: a dark console. Chart colours are the
five categorical slots checked against that dark card.
"""
import json
import sys
from html import escape as esc

DATA = json.load(open(sys.argv[1], encoding="utf-8"))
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
    out.append(text(44, 92, "MAHIR GALORIYA  //  LEAD QA ENGINEER", 12, CYAN, 700, extra='letter-spacing="2.4"', mono=True))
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
    return svg(H, "\n".join(out), "Mahir Galoriya, Lead QA Engineer. I break systems before production does. Developer turned system breaker: root cause analysis, reverse engineering, security and performance testing, automation and CI release gates.", style, defs)


# ------------------------------------------------------------------ scoreboard
def scoreboard():
    H = 128
    tiles = DATA["tiles"]
    gap = 14
    tw = (W - gap * (len(tiles) - 1)) / len(tiles)
    colours = (CYAN, LIME, PINK, AMBER)
    out = []
    for i, tile in enumerate(tiles):
        x = i * (tw + gap)
        out.append('<rect x="%.1f" y="0.5" width="%.1f" height="%d" rx="12" fill="%s" stroke="%s"/>' % (x + 0.5, tw - 1, H - 1, PANEL, LINE))
        out.append('<rect x="%.1f" y="0.5" width="%.1f" height="3" rx="1.5" fill="%s"/>' % (x + 18, tw - 36, colours[i % 4]))
        out.append(text(x + 18, 56, tile["value"], 38, colours[i % 4], 800, extra='letter-spacing="-0.5"'))
        out.append(text(x + 18, 84, tile["label"][0], 12.5, SOFT))
        out.append(text(x + 18, 102, tile["label"][1], 12.5, SOFT))
    return svg(H, "\n".join(out), "Scoreboard: " + "; ".join("%s %s %s" % (x["value"], x["label"][0], x["label"][1]) for x in tiles))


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
    H = 368
    left, right, top = 176, 60, 152
    plot_w = W - left - right
    axis_max = 60
    px = plot_w / axis_max
    row_h, bar_h = 54, 22
    out = [panel(H), eyebrow("LIVE FIRE")]
    out.append(text(28, 64, "%d TESTS AIMED AT THREE LIVE PRODUCTS" % total, 20, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "Automated Playwright tests by suite and area, grouped by the spec file they live in", 12.5, SOFT))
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
    return svg(H, "\n".join(out), "Stacked bar chart: automated tests by suite and area, %d in total" % total)


# ------------------------------------------------------- bars: code by language
def languages():
    langs = DATA["languages"]
    total = sum(b for _, b in langs)
    shown = [(n, b) for n, b in langs if b / total >= 0.005]
    rest = [(n, b) for n, b in langs if b / total < 0.005]
    row_h, bar_h, top, left, right = 38, 20, 112, 136, 84
    H = top + row_h * len(shown) + (40 if rest else 22)
    plot_w = W - left - right
    biggest = max(b for _, b in shown)
    out = [panel(H), eyebrow("SOURCE")]
    out.append(text(28, 64, "WHAT THE CODE IS WRITTEN IN", 20, INK, 800, extra='letter-spacing="-0.2"'))
    out.append(text(28, 85, "Share of bytes across my %d public repositories, as GitHub counts them" % DATA["repo_count"], 12.5, SOFT))
    for r, (name, b) in enumerate(shown):
        y = top + r * row_h
        w = max(3, plot_w * b / biggest)
        out.append(text(28, y + 14.5, name, 13, INK, 600))
        out.append(right_rounded(left, y, w, bar_h, 4, SERIES[0]))
        out.append(text(left + w + 8, y + 14.5, "%.1f%%" % (100 * b / total), 12.5, INK, 700))
    if rest:
        names = " and ".join(n for n, _ in rest)
        out.append(text(28, top + row_h * len(shown) + 14, "%s together make up under 0.5%% and are not drawn." % names, 11.5, SOFT))
    return svg(H, "\n".join(out), "Bar chart: code by language. " + ", ".join("%s %.1f%%" % (n, 100 * b / total) for n, b in shown))


files = {
    "hero.svg": hero(),
    "scoreboard.svg": scoreboard(),
    "pipeline.svg": pipeline(),
    "rca.svg": rca(),
    "tests.svg": tests(),
    "languages.svg": languages(),
}
for name, content in files.items():
    open("%s/%s" % (OUT, name), "w", encoding="utf-8").write(content)
    print("wrote %-16s %5d bytes" % (name, len(content)))
