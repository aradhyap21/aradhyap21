#!/usr/bin/env python3
"""Generate the profile README's SVG artwork in light and dark variants.

Run from the repository root:  python3 assets/build.py
Every SVG in assets/ is rewritten. Edit content here, not in the SVG files.

GitHub shows README images as <img>, so the artwork can animate (CSS and SMIL)
but cannot react to hover or run scripts. Clickable parts are separate images
wrapped in links in README.md (the pill-*.svg buttons).
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

# Hues carry meaning across every piece:
#   violet = AI / LLMs   coral = primary   teal = vision & infra
#   amber  = data / cloud   pink = outputs & results
THEMES = {
    "light": dict(
        bg="#FAF8F4", grid="#ECE8E0", grid2="#E0DACE", ink="#14161A",
        sub="#4F535A", faint="#868A91", card="#FFFFFF", line="#D5CFC3",
        violet="#5B47E0", coral="#E0441C", teal="#0B8F80", amber="#B86E00", pink="#CC2E66",
        tint=0.10, glow=0.20, on_strong="#FFFFFF",
    ),
    "dark": dict(
        bg="#0B0E14", grid="#141923", grid2="#1C2330", ink="#EEF0F4",
        sub="#A7ADB8", faint="#6B7382", card="#121821", line="#2A3342",
        violet="#9D8CFF", coral="#FF6A3D", teal="#2DD4BF", amber="#FFB547", pink="#FF5C8A",
        tint=0.14, glow=0.30, on_strong="#0B0E14",
    ),
}
HUES = ["violet", "coral", "teal", "amber", "pink"]

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"


def fill(c):
    return f'fill="{c}"'


def style(t, extra=""):
    return f"""<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
  .ink {{ fill: {t['ink']}; }}
  .sub {{ fill: {t['sub']}; }}
  .faint {{ fill: {t['faint']}; }}
  .edge {{ stroke: {t['line']}; stroke-width: 1.5; fill: none; }}
  .flow {{ stroke-width: 2.5; fill: none; stroke-linecap: round;
           stroke-dasharray: 8 220; animation: flow 3.2s linear infinite; }}
  .pulse {{ animation: pulse 2.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  .rise {{ animation: rise .9s cubic-bezier(.2,.7,.2,1) both; }}
  .spin {{ animation: spin 60s linear infinite; transform-origin: center; transform-box: fill-box; }}
  .drift {{ animation: drift 14s ease-in-out infinite alternate; }}
  @keyframes flow {{ from {{ stroke-dashoffset: 228; }} to {{ stroke-dashoffset: 0; }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: .2; transform: scale(1); }} 50% {{ opacity: .85; transform: scale(1.8); }} }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  @keyframes drift {{ from {{ transform: translate(0,0); }} to {{ transform: translate(-60px, 30px); }} }}
{extra}
  @media (prefers-reduced-motion: reduce) {{
    .flow, .pulse, .rise, .spin, .drift {{ animation: none; }}
    .flow {{ stroke-dasharray: none; opacity: .4; }}
  }}
</style>"""


def defs(t, w, h, step=24, extra=""):
    grads = "".join(
        f'<linearGradient id="h-{a}-{b}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{t[a]}"/><stop offset="1" stop-color="{t[b]}"/></linearGradient>'
        for a, b in [("violet", "coral"), ("violet", "pink")])
    rainbow = (f'<linearGradient id="rainbow" x1="0" y1="0" x2="1" y2="0">'
               f'<stop offset="0" stop-color="{t["violet"]}"/><stop offset=".35" stop-color="{t["coral"]}"/>'
               f'<stop offset=".65" stop-color="{t["amber"]}"/><stop offset="1" stop-color="{t["teal"]}"/></linearGradient>')
    orbs = "".join(
        f'<radialGradient id="orb-{c}"><stop offset="0" stop-color="{t[c]}" stop-opacity="{t["glow"]}"/>'
        f'<stop offset="1" stop-color="{t[c]}" stop-opacity="0"/></radialGradient>' for c in HUES)
    return f"""<defs>
  <pattern id="g" width="{step}" height="{step}" patternUnits="userSpaceOnUse">
    <path d="M {step} 0 L 0 0 0 {step}" fill="none" stroke="{t['grid']}" stroke-width="1"/>
  </pattern>
  <pattern id="G" width="{step*5}" height="{step*5}" patternUnits="userSpaceOnUse">
    <rect width="{step*5}" height="{step*5}" fill="url(#g)"/>
    <path d="M {step*5} 0 L 0 0 0 {step*5}" fill="none" stroke="{t['grid2']}" stroke-width="1"/>
  </pattern>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="16"/></clipPath>
  {grads}{rainbow}{orbs}{extra}
</defs>"""


def backdrop(t, w, h, orbs=()):
    out = [f'<rect width="{w}" height="{h}" rx="16" fill="{t["bg"]}"/>', '<g clip-path="url(#frame)">']
    for i, (c, x, y, r) in enumerate(orbs):
        out.append(f'<g class="drift" style="animation-delay:-{i*4}s"><circle cx="{x}" cy="{y}" r="{r}" fill="url(#orb-{c})"/></g>')
    out.append(f'<rect width="{w}" height="{h}" fill="url(#G)" opacity=".7"/></g>')
    return "\n".join(out)


def svg(w, h, title, body, t, css=""):
    label = f'role="img" aria-label="{escape(title)}"' if title else 'aria-hidden="true"'
    ttl = f"<title>{escape(title)}</title>\n" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {label}>\n'
            f'{ttl}{style(t, css)}\n{body}\n</svg>\n')


def text(x, y, s, cls, size, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def crop_marks(t, w, h, m=18, L=10):
    pts = [(m, m, 1, 1), (w - m, m, -1, 1), (m, h - m, 1, -1), (w - m, h - m, -1, -1)]
    return "".join(
        f'<path d="M {x} {y + dy*L} L {x} {y} L {x + dx*L} {y}" stroke="{t["faint"]}" fill="none" stroke-width="1"/>'
        for x, y, dx, dy in pts)


# ---------------------------------------------------------------- banner
TYPED = [  # (phrase, hue) — cycles in the banner's typing line
    ("Machine Learning Engineer", "coral"),
    ("building autonomous AI agents", "violet"),
    ("LLMs · RAG · LangGraph · MCP", "teal"),
    ("real-time multimodal ML", "pink"),
    ("AI product thinking", "amber"),
]
PERIOD = 4 * len(TYPED)  # seconds for one full cycle of TYPED


def typing_css(widths):
    n = len(TYPED)
    slot = 100 / n
    css = []
    for i, (phrase, _) in enumerate(TYPED):
        k, wpx = len(phrase), widths[i]
        s = i * slot
        a, b, c = s + slot * .30, s + slot * .80, s + slot * .90
        pre = f"{s - .01:.2f}% {{ opacity: 0; }}" if i else ""
        css.append(f"""  @keyframes ty{i} {{
    0% {{ transform: scaleX(0); }}
    {s:.2f}% {{ transform: scaleX(0); animation-timing-function: steps({k}, end); }}
    {a:.2f}% {{ transform: scaleX(1); }}
    {b:.2f}% {{ transform: scaleX(1); animation-timing-function: steps({k}, end); }}
    {c:.2f}% {{ transform: scaleX(0); }}
    100% {{ transform: scaleX(0); }} }}
  .ty{i} {{ transform-box: fill-box; transform-origin: 0 0; animation: ty{i} {PERIOD}s infinite; }}
  @keyframes cu{i} {{
    0% {{ opacity: 0; transform: translateX(0); }} {pre}
    {s:.2f}% {{ opacity: 1; transform: translateX(0); animation-timing-function: steps({k}, end); }}
    {a:.2f}% {{ opacity: 1; transform: translateX({wpx:.1f}px); }}
    {b:.2f}% {{ opacity: 1; transform: translateX({wpx:.1f}px); animation-timing-function: steps({k}, end); }}
    {c:.2f}% {{ opacity: 1; transform: translateX(0); }}
    {c + .01:.2f}% {{ opacity: 0; }}
    100% {{ opacity: 0; }} }}
  .cu{i} {{ opacity: 0; animation: cu{i} {PERIOD}s infinite; }}""")
    still = " ".join(f".ty{i} {{ transform: scaleX(0); }}" for i in range(1, n))
    sel = ", ".join([f".ty{i}" for i in range(n)] + [f".cu{i}" for i in range(n)])
    css.append("  @media (prefers-reduced-motion: reduce) { " + sel + " { animation: none !important; } " + still + " }")
    return "\n".join(css)


def banner(t):
    w, h = 1280, 400
    x0, ty, fs = 56, 292, 22
    cw = fs * 0.6  # monospace advance
    widths = [len(p) * cw for p, _ in TYPED]
    clips = "".join(
        f'<clipPath id="tc{i}"><rect class="ty{i}" x="{x0}" y="{ty-fs}" width="{widths[i]+2:.1f}" height="{fs+8}"/></clipPath>'
        for i in range(len(TYPED)))
    name_grad = (f'<linearGradient id="namegrad" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" x2="{x0+520}" y2="0" spreadMethod="reflect">'
                 f'<stop offset="0" stop-color="{t["violet"]}"/><stop offset=".5" stop-color="{t["coral"]}"/>'
                 f'<stop offset="1" stop-color="{t["amber"]}"/>'
                 f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1040 0" dur="12s" repeatCount="indefinite"/>'
                 f'</linearGradient>')
    ring_grad = (f'<linearGradient id="ringgrad" x1="0" y1="0" x2="1" y2="1">'
                 f'<stop offset="0" stop-color="{t["violet"]}"/><stop offset=".5" stop-color="{t["teal"]}"/>'
                 f'<stop offset="1" stop-color="{t["coral"]}"/></linearGradient>')
    b = [defs(t, w, h, extra=clips + name_grad + ring_grad),
         backdrop(t, w, h, [("violet", 1040, 60, 300), ("coral", 260, 420, 320), ("teal", 1220, 380, 240)]),
         crop_marks(t, w, h)]

    # status chip
    b.append(f'<rect x="{x0}" y="50" width="236" height="30" rx="15" fill="{t["teal"]}" fill-opacity="{t["tint"]}" stroke="{t["teal"]}" stroke-opacity=".5"/>')
    b.append(f'<circle cx="{x0+18}" cy="65" r="8" fill="{t["teal"]}" class="pulse"/><circle cx="{x0+18}" cy="65" r="4" fill="{t["teal"]}"/>')
    b.append(text(x0 + 34, 70, "OPEN TO COLLABORATION", "mono", 12, 700, extra=fill(t["teal"]) + ' letter-spacing="1.5"'))

    b.append(text(x0, 168, "Aradhya Rahul", "sans", 66, 800, extra='fill="url(#namegrad)" letter-spacing="-2"'))
    b.append(text(x0, 238, "Pandey", "sans", 66, 800, extra='fill="url(#namegrad)" letter-spacing="-2"'))

    # typing line
    b.append(text(x0 - 24, ty, "›", "mono faint", fs, 700))
    for i, (p, hue) in enumerate(TYPED):
        b.append(f'<g clip-path="url(#tc{i})">{text(x0, ty, p, "mono", fs, 600, extra=fill(t[hue]))}</g>')
        b.append(f'<rect class="cu{i}" x="{x0+2}" y="{ty-fs+3}" width="11" height="{fs+2}" fill="{t[hue]}"/>')

    b.append(text(x0, 344, "ML INTERN @ IISc BENGALURU  ·  B.TECH CSE @ SRM IST  ·  AWS CERTIFIED ML ENGINEER",
                  "mono sub", 12, 500, extra='letter-spacing="1"'))
    b.append(f'<rect x="{x0}" y="358" width="96" height="3" rx="1.5" fill="url(#rainbow)"/>')

    # agent loop
    cx, cy, r = 1000, 196, 116
    labels = [("design", "violet"), ("execute", "coral"), ("analyze", "teal"), ("optimize", "amber"), ("report", "pink")]
    nodes = []
    for i, (lab, hue) in enumerate(labels):
        a = -math.pi / 2 + i * 2 * math.pi / len(labels)
        nodes.append((cx + r * math.cos(a), cy + r * math.sin(a), lab, hue))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r+22}" fill="none" stroke="url(#ringgrad)" stroke-width="1.5" stroke-dasharray="2 9" class="spin" opacity=".9"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" class="edge" stroke-dasharray="3 5"/>')
    for i, (x, y, _, hue) in enumerate(nodes):
        b.append(f'<path d="M {cx} {cy} L {x:.1f} {y:.1f}" class="edge"/>')
        b.append(f'<path d="M {cx} {cy} L {x:.1f} {y:.1f}" class="flow" stroke="{t[hue]}" style="animation-delay:{i*0.64:.2f}s"/>')
    for i, (x, y, lab, hue) in enumerate(nodes):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{t[hue]}" class="pulse" style="animation-delay:{i*0.48:.2f}s"/>')
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{t["card"]}" stroke="{t[hue]}" stroke-width="3"/>')
        dx = 0 if abs(x - cx) < 5 else (26 if x > cx else -26)
        anchor = "middle" if dx == 0 else ("start" if dx > 0 else "end")
        dy = -20 if y < cy - 60 else (26 if y > cy + 40 else 5)
        b.append(text(round(x + dx), round(y + dy), lab, "mono", 13, 700, anchor, fill(t[hue])))
    b.append(f'<rect x="{cx-64}" y="{cy-20}" width="128" height="40" rx="8" fill="{t["ink"]}"/>')
    b.append(f'<rect x="{cx-56}" y="{cy+16}" width="112" height="3" rx="1.5" fill="url(#rainbow)"/>')
    b.append(text(cx, cy + 4, "orchestrator", "mono", 13, 700, "middle", fill(t["bg"])))
    b.append(text(cx, 374, "fig. 01 — autonomous lab agent loop (RoboChemist)", "mono faint", 11, 400, "middle"))
    return svg(w, h, "Aradhya Rahul Pandey — Machine Learning Engineer building autonomous, agentic and multimodal AI systems",
               "\n".join(b), t, typing_css(widths))


# ---------------------------------------------------------------- metrics
METRICS = [
    ("91%", "plate-recognition accuracy", "YOLOv8 + EasyOCR · 2,000+ images", "teal"),
    ("−30%", "manual QA effort", "CI/CD · 85% line coverage", "coral"),
    ("2×", "faster study pipeline", "AURA · ~90s → ~45s", "violet"),
    ("25–30", "FPS real-time inference", "EchoMind · up from 5–12", "pink"),
]


def metrics(t):
    w, h = 1280, 176
    b = [defs(t, w, h), backdrop(t, w, h)]
    pad, gap = 24, 16
    cw = (w - 2 * pad - 3 * gap) / 4
    for i, (big, lab, note, hue) in enumerate(METRICS):
        x = pad + i * (cw + gap)
        c = t[hue]
        b.append(f'<g class="rise" style="animation-delay:{i*.12:.2f}s">')
        b.append(f'<rect x="{x:.1f}" y="24" width="{cw:.1f}" height="128" rx="12" fill="{t["card"]}" stroke="{c}" stroke-opacity=".45"/>')
        b.append(f'<rect x="{x:.1f}" y="24" width="{cw:.1f}" height="128" rx="12" fill="{c}" fill-opacity="{t["tint"]*.6:.3f}"/>')
        b.append(f'<circle cx="{x+cw-34:.1f}" cy="58" r="40" fill="url(#orb-{hue})"/>')
        b.append(f'<circle cx="{x+cw-34:.1f}" cy="58" r="5" fill="{c}" class="pulse" style="animation-delay:{i*.5}s"/>')
        b.append(f'<circle cx="{x+cw-34:.1f}" cy="58" r="3" fill="{c}"/>')
        b.append(text(round(x + 24), 88, big, "sans", 46, 800, extra=fill(c) + ' letter-spacing="-1.5"'))
        b.append(text(round(x + 24), 116, lab, "sans ink", 15, 600))
        b.append(text(round(x + 24), 136, note, "mono faint", 11))
        b.append('</g>')
    return svg(w, h, "Selected results: " + "; ".join(f"{m[0]} {m[1]}" for m in METRICS), "\n".join(b), t)


# ---------------------------------------------------------------- pipeline diagrams
def box(t, x, y, w, h, title, lines=(), hue="violet", strong=None):
    c = t[hue]
    if strong:
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#{strong})"/>',
               text(x + 16, y + 28, title, "sans", 16, 800, extra=fill(t["on_strong"]))]
        out += [text(x + 16, y + 49 + k * 17, ln, "mono", 11, 600, extra=fill(t["on_strong"]) + ' fill-opacity=".92"')
                for k, ln in enumerate(lines)]
        return "\n".join(out)
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{t["card"]}" stroke="{c}" stroke-opacity=".5"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}" fill-opacity="{t["tint"]*.7:.3f}"/>',
           f'<rect x="{x}" y="{y+12}" width="3" height="{h-24}" rx="1.5" fill="{c}"/>',
           text(x + 16, y + 26, title, "sans", 15, 700, extra=fill(c))]
    out += [text(x + 16, y + 46 + k * 17, ln, "mono sub", 11) for k, ln in enumerate(lines)]
    return "\n".join(out)


def arrow(t, x1, y1, x2, y2, hue, delay=0.0):
    mid = (x1 + x2) / 2
    d = f"M {x1} {y1} C {mid} {y1}, {mid} {y2}, {x2} {y2}"
    return (f'<path d="{d}" class="edge"/>'
            f'<path d="{d}" class="flow" stroke="{t[hue]}" style="animation-delay:{delay:.2f}s"/>'
            f'<path d="M {x2-7} {y2-5} L {x2} {y2} L {x2-7} {y2+5}" stroke="{t[hue]}" stroke-width="2" fill="none" stroke-linecap="round"/>')


def header(t, fig, name, tagline, hue):
    return "\n".join([
        f'<rect x="32" y="30" width="{len(fig)*8.2+26:.0f}" height="24" rx="12" fill="{t[hue]}" fill-opacity="{t["tint"]}"/>',
        text(45, 46, fig, "mono", 11, 700, extra=fill(t[hue]) + ' letter-spacing="1.5"'),
        text(32, 90, name, "sans ink", 28, 800, extra='letter-spacing="-.6"'),
        text(32, 114, tagline, "sans sub", 15),
    ])


def aura(t):
    w, h = 1280, 372
    b = [defs(t, w, h), backdrop(t, w, h, [("violet", 1160, 80, 260), ("teal", 600, 400, 260)]),
         header(t, "FIG. 02 — AURA", "AURA · AI study assistant",
                "Raw PDF in, seven structured study artifacts out, in under 15 seconds.", "violet")]
    Y = 160
    b.append(box(t, 32, Y + 40, 150, 80, "PDF", ["raw lecture notes"], "amber"))
    b.append(box(t, 230, Y + 40, 210, 80, "Chunker", ["custom windows that fit", "BART's 1,024-token limit"], "pink"))
    b.append(box(t, 490, Y - 10, 240, 80, "Local GPU", ["bart-large-cnn", "flan-t5-base (fine-tuned)"], "teal"))
    b.append(box(t, 490, Y + 90, 240, 80, "Cloud LLM", ["concurrent via 3-thread", "ThreadPoolExecutor"], "violet"))
    b.append(box(t, 780, Y + 40, 200, 80, "Recombine", ["beam-search merge", "of chunk outputs"], "coral"))
    b.append(box(t, 1030, Y + 18, 218, 124, "7 artifacts", ["summaries · MCQs", "flashcards · flowcharts", "+ 3 more", "ROUGE up to +15%"], strong="h-violet-coral"))
    b.append(arrow(t, 182, Y + 80, 230, Y + 80, "amber", 0))
    b.append(arrow(t, 440, Y + 80, 490, Y + 30, "teal", .4))
    b.append(arrow(t, 440, Y + 80, 490, Y + 130, "violet", .6))
    b.append(arrow(t, 730, Y + 30, 780, Y + 80, "teal", 1.0))
    b.append(arrow(t, 730, Y + 130, 780, Y + 80, "violet", 1.2))
    b.append(arrow(t, 980, Y + 80, 1030, Y + 80, "coral", 1.6))
    b.append(f'<rect x="520" y="{Y+180}" width="180" height="22" rx="11" fill="{t["teal"]}" fill-opacity="{t["tint"]}"/>')
    b.append(text(610, Y + 195, "parallel · ~90s → ~45s", "mono", 11, 700, "middle", fill(t["teal"])))
    return svg(w, h, "AURA pipeline: PDF, chunker, local and cloud models in parallel, recombination, seven study artifacts",
               "\n".join(b), t)


def echomind(t):
    w, h = 1280, 372
    b = [defs(t, w, h), backdrop(t, w, h, [("pink", 1180, 320, 260), ("violet", 560, 60, 240)]),
         header(t, "FIG. 03 — ECHOMIND", "EchoMind · multimodal emotion intelligence",
                "Text, face and voice signals fused in real time into one emotional read.", "pink")]
    Y = 146
    b.append(box(t, 32, Y, 300, 62, "Text", ["RoBERTa · GoEmotions 58K · F1 ≥ 0.65"], "violet"))
    b.append(box(t, 32, Y + 76, 300, 62, "Face", ["webcam · async thread · 25–30 FPS"], "teal"))
    b.append(box(t, 32, Y + 152, 300, 62, "Audio", ["speech signal features"], "amber"))
    b.append(box(t, 440, Y + 56, 260, 102, "Late fusion", ["weighted text / face / audio", "user-adjustable weights"], strong="h-violet-pink"))
    b.append(box(t, 820, Y + 66, 170, 82, "FastAPI", ["serving layer"], "teal"))
    b.append(box(t, 1060, Y + 66, 188, 82, "Emotion", ["live prediction"], "pink"))
    for k, hue in enumerate(["violet", "teal", "amber"]):
        b.append(arrow(t, 332, Y + 31 + k * 76, 440, Y + 107, hue, k * .3))
    b.append(arrow(t, 700, Y + 107, 820, Y + 107, "pink", 1.0))
    b.append(arrow(t, 990, Y + 107, 1060, Y + 107, "pink", 1.4))
    b.append(f'<rect x="410" y="{Y+172}" width="320" height="22" rx="11" fill="{t["violet"]}" fill-opacity="{t["tint"]}"/>')
    b.append(text(570, Y + 187, "text model published on Hugging Face Hub", "mono", 11, 700, "middle", fill(t["violet"])))
    return svg(w, h, "EchoMind architecture: text, face and audio models feed a weighted late-fusion layer served by FastAPI",
               "\n".join(b), t)


def engram(t):
    w, h = 1280, 452
    b = [defs(t, w, h, extra=(f'<linearGradient id="h-teal-violet" x1="0" y1="0" x2="1" y2="0">'
                              f'<stop offset="0" stop-color="{t["teal"]}"/><stop offset="1" stop-color="{t["violet"]}"/></linearGradient>')),
         backdrop(t, w, h, [("teal", 1160, 120, 280), ("amber", 380, 460, 260)]),
         header(t, "FIG. 04 — ENGRAM", "Engram · AI memory engine",
                "Knowledge stored as a temporal graph that forgets like we do, and retrieved by causal paths, not just similar text.", "teal")]
    # write path
    W = 160
    b.append(text(32, W - 12, "WRITE PATH", "mono faint", 11, 700, extra='letter-spacing="1.5"'))
    b.append(box(t, 32, W, 170, 78, "Text / PDF / Word", ["notes, docs, uploads"], "amber"))
    b.append(box(t, 240, W, 220, 78, "Extract", ["NVIDIA NIM LLM →", "entities + relations"], "violet"))
    b.append(box(t, 498, W, 232, 78, "Resolve entities", ["embeddings + LLM scoring", "MERGE · CREATE_NEW · …"], "violet"))
    b.append(box(t, 768, W, 214, 78, "Conflict check", ["exclusive facts invalidate", "older edges, no overwrite"], "coral"))
    b.append(box(t, 1020, W - 6, 228, 90, "Knowledge graph", ["temporal nodes + edges", "Supabase Postgres", "SQLite fallback"], strong="h-teal-violet"))
    b.append(arrow(t, 202, W + 39, 240, W + 39, "amber", 0))
    b.append(arrow(t, 460, W + 39, 498, W + 39, "violet", .4))
    b.append(arrow(t, 730, W + 39, 768, W + 39, "violet", .8))
    b.append(arrow(t, 982, W + 39, 1020, W + 39, "coral", 1.2))
    # bus from the graph down to retrieval
    R = 318
    bus = f"M 1134 {W+84} V {R-26} H 390 V {R}"
    b.append(f'<path d="{bus}" class="edge"/>')
    b.append(f'<path d="{bus}" class="flow" stroke="{t["teal"]}" style="animation-delay:1.6s"/>')
    b.append(f'<path d="M 385 {R-7} L 390 {R} L 395 {R-7}" stroke="{t["teal"]}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    b.append(f'<rect x="640" y="{R-37}" width="244" height="22" rx="11" fill="{t["bg"]}"/>')
    b.append(f'<rect x="640" y="{R-37}" width="244" height="22" rx="11" fill="{t["teal"]}" fill-opacity="{t["tint"]}"/>')
    b.append(text(762, R - 22, "edges fade: R = e^(−t/S)", "mono", 11, 700, "middle", fill(t["teal"])))
    # read path
    b.append(text(32, R - 12, "READ PATH", "mono faint", 11, 700, extra='letter-spacing="1.5"'))
    b.append(box(t, 32, R, 170, 78, "Question", ["natural language"], "pink"))
    b.append(box(t, 240, R, 300, 78, "Decay-weighted Dijkstra", ["multi-source causal paths", "recall strengthens memories"], "teal"))
    b.append(box(t, 578, R, 250, 78, "Rank", ["newer facts outrank old", "relations matching the question"], "amber"))
    b.append(box(t, 866, R, 382, 78, "Insight synthesis", ["LLM surfaces non-obvious links across", "the retrieved paths"], strong="h-violet-pink"))
    b.append(arrow(t, 202, R + 39, 240, R + 39, "pink", 0.2))
    b.append(arrow(t, 540, R + 39, 578, R + 39, "teal", .6))
    b.append(arrow(t, 828, R + 39, 866, R + 39, "amber", 1.0))
    b.append(text(32, R + 112, "+ Recursive Language Model: the LLM writes code and recurses over slices to answer across long context",
                  "mono sub", 11, 500))
    return svg(w, h, "Engram architecture: text is extracted into entities and relations, resolved, conflict-checked and stored "
               "as a temporal knowledge graph; questions are answered by decay-weighted Dijkstra retrieval, ranking and LLM insight synthesis",
               "\n".join(b), t)


ASQL_RULES = [  # (id, short name, severity)
    ("AP-01", "SELECT *", "HIGH"), ("AP-02", "non-sargable WHERE", "HIGH"),
    ("AP-03", "cartesian join", "CRITICAL"), ("AP-04", "leading % wildcard", "CRITICAL"),
    ("AP-05", "IN-subquery", "MEDIUM"), ("AP-06", "UNION without ALL", "LOW"),
]
SEVERITY_HUE = {"CRITICAL": "coral", "HIGH": "amber", "MEDIUM": "violet", "LOW": "teal"}


def asql(t):
    w, h = 1280, 470
    b = [defs(t, w, h, extra=(f'<linearGradient id="h-coral-pink" x1="0" y1="0" x2="1" y2="0">'
                              f'<stop offset="0" stop-color="{t["coral"]}"/><stop offset="1" stop-color="{t["pink"]}"/></linearGradient>')),
         backdrop(t, w, h, [("coral", 1180, 90, 280), ("violet", 420, 470, 260)]),
         header(t, "FIG. 05 — ASQL", "ASQL · SQL anti-pattern engine",
                "Like ESLint for SQL: deterministic AST analysis that flags, explains and rewrites slow queries. No ML, no hallucinations.", "coral")]
    Y = 166
    b.append(box(t, 32, Y + 10, 150, 80, "SQL files", ["a folder of *.sql", "any encoding"], "amber"))
    b.append(box(t, 220, Y + 10, 216, 80, "Parser", ["sqlglot → AST", "isolates syntax errors"], "violet"))
    b.append(box(t, 474, Y + 10, 196, 80, "Rule engine", ["6 deterministic rules", "exact file + line"], "coral"))
    b.append(box(t, 708, Y - 14, 238, 76, "Flag + rewrite", ["severity + inline markers", "AST rewrite for every rule"], "pink"))
    b.append(box(t, 708, Y + 76, 238, 76, "Cost proxy", ["SQLite EXPLAIN QUERY PLAN", "full scan vs index used"], "teal"))
    b.append(box(t, 984, Y - 14, 264, 166, "Reports", ["terminal summary table", "schema-validated findings.json", "interactive HTML dashboard", "side-by-side original vs fix", "Three.js · Chart.js"], strong="h-coral-pink"))
    b.append(arrow(t, 182, Y + 50, 220, Y + 50, "amber", 0))
    b.append(arrow(t, 436, Y + 50, 474, Y + 50, "violet", .4))
    b.append(arrow(t, 670, Y + 50, 708, Y + 24, "pink", .8))
    b.append(arrow(t, 670, Y + 50, 708, Y + 114, "teal", 1.0))
    b.append(arrow(t, 946, Y + 24, 984, Y + 24, "pink", 1.3))
    b.append(arrow(t, 946, Y + 114, 984, Y + 114, "teal", 1.5))
    # rules strip
    R = 364
    b.append(text(32, R - 14, "RULES", "mono faint", 11, 700, extra='letter-spacing="1.5"'))
    lx = 1248
    for sev in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]:
        lw = len(sev) * 6.6 + 22
        lx -= lw
        b.append(f'<circle cx="{lx+5:.0f}" cy="{R-18}" r="4" fill="{t[SEVERITY_HUE[sev]]}"/>')
        b.append(text(round(lx + 14), R - 14, sev, "mono faint", 11, 700))
        lx -= 8
    x = 32
    gap = 10
    widths = [len(f"{i} {n}") * 6.9 + 30 for i, n, _ in ASQL_RULES]
    scale = (w - 64 - gap * (len(widths) - 1)) / sum(widths)
    for (rid, name, sev), cw in zip(ASQL_RULES, widths):
        cw *= scale
        c = t[SEVERITY_HUE[sev]]
        b.append(f'<rect x="{x:.1f}" y="{R-4}" width="{cw:.1f}" height="34" rx="17" fill="{c}" fill-opacity="{t["tint"]:.2f}" stroke="{c}" stroke-opacity=".5"/>')
        b.append(f'<text x="{x + cw/2:.1f}" y="{R+17}" class="mono" font-size="12" font-weight="700" text-anchor="middle">'
                 f'<tspan fill="{c}">{rid}</tspan><tspan fill="{t["ink"]}" font-weight="500"> {escape(name)}</tspan></text>')
        x += cw + gap
    b.append(text(32, R + 72, "77 tests · 89% engine coverage · 2,600+ benchmark files scanned: Spider, BIRD, TPC-H, Join Order Benchmark and more",
                  "mono sub", 11, 500))
    return svg(w, h, "ASQL architecture: SQL files are parsed into ASTs, checked by six deterministic anti-pattern rules, "
               "flagged with severity and rewritten, cost-checked with SQLite EXPLAIN, and reported as terminal output, JSON and an HTML dashboard",
               "\n".join(b), t)


# ---------------------------------------------------------------- skills board
SKILLS = [
    ("LANGUAGES", "coral", ["Python", "C++", "SQL"]),
    ("ML & AI", "violet", ["PyTorch", "Hugging Face Transformers", "LLM fine-tuning", "RAG", "LangGraph", "MCP", "OpenAI API"]),
    ("VISION & AUDIO", "teal", ["YOLOv8", "EasyOCR", "Multimodal fusion"]),
    ("BACKEND & DATA", "amber", ["FastAPI", "PostgreSQL", "SQLite", "sqlglot", "Pandas", "Streamlit"]),
    ("CLOUD & DEVOPS", "pink", ["AWS SageMaker", "AWS Bedrock", "Docker", "GitHub Actions", "SonarQube", "pytest", "NVIDIA NIM"]),
]


def skills(t):
    w = 1280
    row_h, top = 58, 28
    h = top * 2 + row_h * len(SKILLS) - 14
    b = [defs(t, w, h), backdrop(t, w, h, [("violet", 1100, 0, 280), ("amber", 200, h, 240)])]
    for r, (label, hue, items) in enumerate(SKILLS):
        y = top + r * row_h
        c = t[hue]
        b.append(f'<g class="rise" style="animation-delay:{r*.1:.1f}s">')
        b.append(f'<circle cx="44" cy="{y+22}" r="5" fill="{c}"/>')
        b.append(text(60, y + 27, label, "mono", 12, 700, extra=fill(c) + ' letter-spacing="1.5"'))
        x = 240
        for it in items:
            cwid = len(it) * 7.8 + 28
            b.append(f'<rect x="{x}" y="{y+5}" width="{cwid:.0f}" height="34" rx="17" fill="{c}" fill-opacity="{t["tint"]:.2f}" stroke="{c}" stroke-opacity=".45"/>')
            b.append(text(round(x + cwid / 2), y + 27, it, "mono", 13, 600, "middle", fill(t["ink"])))
            x += cwid + 10
        b.append('</g>')
        if r < len(SKILLS) - 1:
            b.append(f'<path d="M 32 {y+row_h-7} H {w-32}" stroke="{t["line"]}" stroke-dasharray="2 6"/>')
    alt = "Skills — " + "; ".join(f"{l.title()}: {', '.join(i)}" for l, _, i in SKILLS)
    return svg(w, h, alt, "\n".join(b), t)


# ---------------------------------------------------------------- divider
def divider(t):
    w, h = 1280, 28
    b = [f'<defs><linearGradient id="dv" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="{t["violet"]}" stop-opacity="0"/><stop offset=".2" stop-color="{t["violet"]}"/>'
         f'<stop offset=".45" stop-color="{t["coral"]}"/><stop offset=".7" stop-color="{t["amber"]}"/>'
         f'<stop offset=".85" stop-color="{t["teal"]}"/><stop offset="1" stop-color="{t["teal"]}" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="glint" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>',
         f'<rect x="0" y="13" width="{w}" height="2" rx="1" fill="url(#dv)"/>',
         f'<rect x="-160" y="12" width="160" height="4" rx="2" fill="url(#glint)" class="glide"/>']
    for i, c in enumerate(["violet", "coral", "amber", "teal"]):
        x = w / 2 - 36 + i * 24
        b.append(f'<rect x="{x-4}" y="10" width="8" height="8" rx="2" fill="{t[c]}" transform="rotate(45 {x} 14)"/>')
    css = (f"  .glide {{ animation: glide 5s cubic-bezier(.6,0,.4,1) infinite; }}\n"
           f"  @keyframes glide {{ from {{ transform: translateX(0); }} to {{ transform: translateX({w+160}px); }} }}\n"
           f"  @media (prefers-reduced-motion: reduce) {{ .glide {{ animation: none; opacity: 0; }} }}")
    return svg(w, h, "", "\n".join(b), t, css)


# ---------------------------------------------------------------- pill buttons
PILLS = {  # file id: (label, hue, glyph)
    "about": ("About", "violet", "↓"),
    "experience": ("Experience", "coral", "↓"),
    "projects": ("Projects", "teal", "↓"),
    "skills": ("Skills", "amber", "↓"),
    "linkedin": ("LinkedIn", "violet", "↗"),
    "email": ("Email", "coral", "↗"),
    "github": ("GitHub", "teal", "↗"),
}


def pill(t, label, hue, glyph):
    c = t[hue]
    w, h = int(len(label) * 9.2 + 90), 44
    b = [f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{(h-2)/2}" fill="{t["card"]}" stroke="{c}" stroke-opacity=".6"/>',
         f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{(h-2)/2}" fill="{c}" fill-opacity="{t["tint"]:.2f}"/>',
         f'<circle cx="24" cy="22" r="9" fill="{c}" class="pulse"/>',
         f'<circle cx="24" cy="22" r="4.5" fill="{c}"/>',
         text(42, 27, label.upper(), "mono", 13, 700, extra=fill(t["ink"]) + ' letter-spacing="1.2"'),
         text(w - 24, 28, glyph, "sans", 16, 700, "middle", fill(c))]
    return svg(w, h, label, "\n".join(b), t)


def main():
    for f in OUT.glob("*.svg"):
        f.unlink()
    jobs = [("banner", banner), ("metrics", metrics), ("aura", aura), ("echomind", echomind), ("engram", engram), ("asql", asql),
            ("skills", skills), ("divider", divider)]
    for theme, t in THEMES.items():
        for name, fn in jobs:
            (OUT / f"{name}-{theme}.svg").write_text(fn(t), encoding="utf-8")
        for pid, (label, hue, glyph) in PILLS.items():
            (OUT / f"pill-{pid}-{theme}.svg").write_text(pill(t, label, hue, glyph), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "SVGs to", OUT)


if __name__ == "__main__":
    main()
