"""Builds the SVG assets for the GitHub profile README.

usage: build_assets.py <data.json> <out_dir>

data.json holds the real numbers (test counts per suite and area, bytes per
language). Every chart is drawn in a light and a dark variant; the README picks
one with <picture> and prefers-color-scheme.
"""
import json
import sys
from html import escape as esc

DATA = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2].rstrip("/")

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
W = 880

THEMES = {
    "light": {
        "card": "#ffffff", "border": "#d0d7de", "ink": "#191919", "soft": "#666666", "grid": "#e6e8eb",
        # categorical slots 1-5, validated against the light card
        "series": ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"],
        "on_fill": ["#ffffff", "#ffffff", "#ffffff", "#0b0b0b", "#ffffff"],
        "accent": "#257de0",
    },
    "dark": {
        "card": "#0d1117", "border": "#30363d", "ink": "#efefef", "soft": "#9c9c9c", "grid": "#21262d",
        # the same five hues stepped for the dark card
        "series": ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b"],
        "on_fill": ["#ffffff", "#ffffff", "#ffffff", "#ffffff", "#ffffff"],
        "accent": "#338ced",
    },
}


def svg(width, height, body, title):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">\n'
        '<title>%s</title>\n<style>text{font-family:%s}</style>\n%s\n</svg>\n'
        % (width, height, width, height, esc(title, quote=True), esc(title), FONT, body)
    )


def card(t, height):
    return '<rect x="0.5" y="0.5" width="%d" height="%d" rx="10" fill="%s" stroke="%s"/>' % (W - 1, height - 1, t["card"], t["border"])


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return '<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (
        x, y, size, weight, fill, anchor, (" " + extra) if extra else "", esc(s))


def right_rounded(x, y, w, h, r, fill):
    """A bar segment that is square at the baseline side and rounded at the data end."""
    r = min(r, w, h / 2)
    d = "M%.1f %.1f h%.1f a%.1f %.1f 0 0 1 %.1f %.1f v%.1f a%.1f %.1f 0 0 1 -%.1f %.1f h-%.1f z" % (
        x, y, w - r, r, r, r, r, h - 2 * r, r, r, r, r, w - r)
    return '<path d="%s" fill="%s"/>' % (d, fill)


# ---------------------------------------------------------------- stat tiles
def tiles(t):
    H = 124
    gap, n = 16, len(DATA["tiles"])
    tw = (W - gap * (n - 1)) / n
    out = []
    for i, tile in enumerate(DATA["tiles"]):
        x = i * (tw + gap)
        out.append('<rect x="%.1f" y="0.5" width="%.1f" height="%d" rx="10" fill="%s" stroke="%s"/>' % (x + 0.5, tw - 1, H - 1, t["card"], t["border"]))
        out.append('<rect x="%.1f" y="22" width="3" height="30" rx="1.5" fill="%s"/>' % (x + 20, t["accent"]))
        out.append(text(x + 34, 49, tile["value"], 32, t["ink"], 700))
        out.append(text(x + 20, 80, tile["label"][0], 13, t["soft"]))
        out.append(text(x + 20, 99, tile["label"][1], 13, t["soft"]))
    return svg(W, H, "\n".join(out), "Key numbers: " + "; ".join("%s %s %s" % (x["value"], x["label"][0], x["label"][1]) for x in DATA["tiles"]))


# ------------------------------------------------- stacked bars: tests by area
def tests(t):
    suites, areas = DATA["suites"], DATA["areas"]
    total = sum(sum(s["counts"]) for s in suites)
    H = 338
    left, right, top = 172, 56, 122
    plot_w = W - left - right
    axis_max = 60
    px = plot_w / axis_max
    row_h, bar_h = 54, 22
    out = [card(t, H)]
    out.append(text(24, 36, "Automated tests by suite and area", 16, t["ink"], 600))
    out.append(text(24, 57, "%d Playwright tests in three public suites, grouped by the spec file they live in" % total, 12.5, t["soft"]))
    # legend
    lx = 24
    for i, a in enumerate(areas):
        out.append('<rect x="%.1f" y="78" width="12" height="12" rx="3" fill="%s"/>' % (lx, t["series"][i]))
        out.append(text(lx + 18, 88.5, a, 12, t["soft"]))
        lx += 18 + len(a) * 6.35 + 20
    # gridlines and ticks
    base_y = top + row_h * len(suites)
    for v in range(0, axis_max + 1, 10):
        x = left + v * px
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1"/>' % (x, top - 6, x, base_y, t["grid"]))
        out.append(text(x, base_y + 18, str(v), 11.5, t["soft"], anchor="middle"))
    out.append(text(left + plot_w, base_y + 38, "tests", 11.5, t["soft"], anchor="end"))
    # bars
    for r, s in enumerate(suites):
        y = top + r * row_h + (row_h - bar_h) / 2
        out.append(text(24, y + 10, s["name"], 13.5, t["ink"], 600))
        out.append(text(24, y + 26, s["design"], 11.5, t["soft"]))
        x = left
        last = max(i for i, c in enumerate(s["counts"]) if c)
        for i, c in enumerate(s["counts"]):
            if not c:
                continue
            w = c * px - 2  # 2px surface gap between segments
            if i == last:
                out.append(right_rounded(x, y, w, bar_h, 4, t["series"][i]))
            else:
                out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s"/>' % (x, y, w, bar_h, t["series"][i]))
            if w >= 16:
                out.append(text(x + w / 2, y + 15.5, str(c), 11.5, t["on_fill"][i], 600, anchor="middle"))
            x += c * px
        out.append(text(x + 8, y + 15.5, str(sum(s["counts"])), 13, t["ink"], 700))
    return svg(W, H, "\n".join(out), "Stacked bar chart: automated tests by suite and area, %d in total" % total)


# ------------------------------------------------------- bars: code by language
def languages(t):
    langs = DATA["languages"]
    total = sum(b for _, b in langs)
    shown = [(n, b) for n, b in langs if b / total >= 0.005]
    rest = [(n, b) for n, b in langs if b / total < 0.005]
    row_h, bar_h, top, left, right = 38, 20, 86, 132, 84
    H = top + row_h * len(shown) + (40 if rest else 22)
    plot_w = W - left - right
    biggest = max(b for _, b in shown)
    out = [card(t, H)]
    out.append(text(24, 36, "Code by language", 16, t["ink"], 600))
    out.append(text(24, 57, "Share of bytes across my %d public repositories, as GitHub counts them" % DATA["repo_count"], 12.5, t["soft"]))
    for r, (name, b) in enumerate(shown):
        y = top + r * row_h
        w = max(3, plot_w * b / biggest)
        out.append(text(24, y + 14.5, name, 13, t["ink"], 500))
        out.append(right_rounded(left, y, w, bar_h, 4, t["series"][0]))
        out.append(text(left + w + 8, y + 14.5, "%.1f%%" % (100 * b / total), 12.5, t["ink"], 600))
    if rest:
        names = " and ".join(n for n, _ in rest)
        out.append(text(24, top + row_h * len(shown) + 14, "%s together make up under 0.5%% and are not drawn." % names, 11.5, t["soft"]))
    return svg(W, H, "\n".join(out), "Bar chart: code by language. " + ", ".join("%s %.1f%%" % (n, 100 * b / total) for n, b in shown))


# ---------------------------------------------------------------------- banner
def banner():
    H = 230
    stages = ["Risk map", "Framework", "CI gate", "Sign-off"]
    out = [
        '<defs>'
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1b33"/><stop offset="1" stop-color="#143d73"/></linearGradient>'
        '<radialGradient id="glow" cx="0.82" cy="0.3" r="0.6"><stop offset="0" stop-color="#3b8cf0" stop-opacity="0.35"/><stop offset="1" stop-color="#3b8cf0" stop-opacity="0"/></radialGradient>'
        '</defs>',
        '<style>'
        '.node{animation:pulse 8s ease-in-out infinite}'
        '.n1{animation-delay:0s}.n2{animation-delay:1.2s}.n3{animation-delay:2.4s}.n4{animation-delay:3.6s}'
        '@keyframes pulse{0%,8%{fill:#143d73;stroke:#6fa8f5}16%,70%{fill:#2ea66a;stroke:#8ee0b3}82%,100%{fill:#143d73;stroke:#6fa8f5}}'
        '@media (prefers-reduced-motion: reduce){.node{animation:none;fill:#2ea66a;stroke:#8ee0b3}}'
        '</style>',
        '<rect width="%d" height="%d" rx="14" fill="url(#bg)"/>' % (W, H),
        '<rect width="%d" height="%d" rx="14" fill="url(#glow)"/>' % (W, H),
    ]
    # faint dot grid, right side
    for gx in range(0, 15):
        for gy in range(0, 5):
            out.append('<circle cx="%d" cy="%d" r="1.4" fill="#ffffff" opacity="0.10"/>' % (500 + gx * 24, 34 + gy * 24))
    out.append(text(40, 62, "LEAD QA ENGINEER", 12.5, "#9ec5ff", 700, extra='letter-spacing="2.4"'))
    out.append(text(40, 112, "Mahir Galoriya", 44, "#ffffff", 700, extra='letter-spacing="-0.5"'))
    out.append(text(40, 146, "I build the QA function, not only the tests.", 17, "#dce8f8", 400))
    out.append(text(40, 190, "Strategy  /  Automation frameworks  /  CI release gates  /  AI evaluation", 12.5, "#9fb6d4", 500))
    # pipeline
    x0, x1, y = 520, 820, 176
    step = (x1 - x0) / (len(stages) - 1)
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#6fa8f5" stroke-width="2" opacity="0.55"/>' % (x0, y, x1, y))
    for i, s in enumerate(stages):
        cx = x0 + i * step
        out.append('<circle class="node n%d" cx="%.1f" cy="%d" r="11" fill="#143d73" stroke="#6fa8f5" stroke-width="2"/>' % (i + 1, cx, y))
        out.append('<path d="M%.1f %d l3.4 3.6 l6 -7" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' % (cx - 4.6, y))
        out.append(text(cx, y + 30, s, 11.5, "#c9dbf3", 500, anchor="middle"))
    return svg(W, H, "\n".join(out), "Mahir Galoriya, Lead QA Engineer. I build the QA function, not only the tests.")


files = {"banner.svg": banner()}
for mode, t in THEMES.items():
    files["tiles-%s.svg" % mode] = tiles(t)
    files["tests-%s.svg" % mode] = tests(t)
    files["languages-%s.svg" % mode] = languages(t)
for name, content in files.items():
    open("%s/%s" % (OUT, name), "w", encoding="utf-8").write(content)
    print("wrote %-22s %5d bytes" % (name, len(content)))
