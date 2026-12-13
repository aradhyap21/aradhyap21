#!/usr/bin/env python3
"""Generate the profile README's SVG artwork in light and dark variants.

Run from the repository root:  python3 assets/build.py
Every SVG in assets/ is rewritten. Edit content here, not in the SVG files.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

THEMES = {
    "light": dict(
        bg="#F7F5F0", grid="#E7E3DA", grid2="#D9D3C6", ink="#15171A",
        sub="#55585E", faint="#8C8F94", card="#FFFFFF", line="#C9C3B6",
        accent="#E8461E", accent_soft="#FBE3DA",
    ),
    "dark": dict(
        bg="#0E1116", grid="#171C24", grid2="#202733", ink="#ECEEF1",
        sub="#A3A9B3", faint="#6B7380", card="#141A22", line="#2C3542",
        accent="#FF6A3D", accent_soft="#2A1A14",
    ),
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"


def style(t):
    return f"""<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
  .ink {{ fill: {t['ink']}; }}
  .sub {{ fill: {t['sub']}; }}
  .faint {{ fill: {t['faint']}; }}
  .acc {{ fill: {t['accent']}; }}
  .edge {{ stroke: {t['line']}; stroke-width: 1.5; fill: none; }}
  .flow {{ stroke: {t['accent']}; stroke-width: 2; fill: none; stroke-linecap: round;
           stroke-dasharray: 6 220; animation: flow 3.2s linear infinite; }}
  .pulse {{ animation: pulse 2.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  .blink {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes flow {{ from {{ stroke-dashoffset: 226; }} to {{ stroke-dashoffset: 0; }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: .25; transform: scale(1); }} 50% {{ opacity: .9; transform: scale(1.6); }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .flow, .pulse, .blink {{ animation: none; }} .flow {{ stroke-dasharray: none; opacity: .35; }} }}
</style>"""


def grid(t, w, h, step=24):
    return f"""<defs>
  <pattern id="g" width="{step}" height="{step}" patternUnits="userSpaceOnUse">
    <path d="M {step} 0 L 0 0 0 {step}" fill="none" stroke="{t['grid']}" stroke-width="1"/>
  </pattern>
  <pattern id="G" width="{step*5}" height="{step*5}" patternUnits="userSpaceOnUse">
    <rect width="{step*5}" height="{step*5}" fill="url(#g)"/>
    <path d="M {step*5} 0 L 0 0 0 {step*5}" fill="none" stroke="{t['grid2']}" stroke-width="1"/>
  </pattern>
</defs>
<rect width="{w}" height="{h}" rx="14" fill="{t['bg']}"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#G)"/>"""


def svg(w, h, title, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}">\n<title>{escape(title)}</title>\n'
            f'{style(t)}\n{body}\n</svg>\n')


def text(x, y, s, cls, size, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def crop_marks(t, w, h, m=18, L=10):
    c = t["faint"]
    pts = [(m, m, 1, 1), (w - m, m, -1, 1), (m, h - m, 1, -1), (w - m, h - m, -1, -1)]
    return "".join(
        f'<path d="M {x} {y + dy*L} L {x} {y} L {x + dx*L} {y}" stroke="{c}" fill="none" stroke-width="1"/>'
        for x, y, dx, dy in pts)


# ---------------------------------------------------------------- banner
def banner(t):
    w, h = 1280, 380
    b = [grid(t, w, h), crop_marks(t, w, h)]
    b.append(text(56, 74, "PORTFOLIO / 2026", "mono faint", 13, 500, extra='letter-spacing="2"'))
    b.append(text(56, 168, "Aradhya Rahul", "sans ink", 62, 700, extra='letter-spacing="-1.5"'))
    b.append(text(56, 236, "Pandey", "sans ink", 62, 700, extra='letter-spacing="-1.5"'))
    b.append(f'<rect x="286" y="222" width="14" height="14" fill="{t["accent"]}" class="blink"/>')
    b.append(text(56, 284, "Machine Learning Engineer — building autonomous,", "sans sub", 20))
    b.append(text(56, 312, "agentic and multimodal AI systems.", "sans sub", 20))
    b.append(text(56, 344, "ML INTERN @ IISc BENGALURU  ·  B.TECH CSE @ SRM IST  ·  AWS CERTIFIED ML ENGINEER",
                  "mono faint", 12, 500, extra='letter-spacing="1"'))

    # agent loop figure (RoboChemist orchestrator)
    cx, cy, r = 1000, 192, 112
    import math
    labels = ["design", "execute", "analyze", "optimize", "report"]
    nodes = []
    for i, lab in enumerate(labels):
        a = -math.pi / 2 + i * 2 * math.pi / len(labels)
        nodes.append((cx + r * math.cos(a), cy + r * math.sin(a), lab))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" class="edge" stroke-dasharray="3 5"/>')
    for i, (x, y, _) in enumerate(nodes):
        b.append(f'<path d="M {cx} {cy} L {x:.1f} {y:.1f}" class="edge"/>')
        b.append(f'<path d="M {cx} {cy} L {x:.1f} {y:.1f}" class="flow" style="animation-delay:{i*0.64:.2f}s"/>')
    for i, (x, y, lab) in enumerate(nodes):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{t["accent"]}" class="pulse" style="animation-delay:{i*0.48:.2f}s"/>')
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{t["card"]}" stroke="{t["ink"]}" stroke-width="2"/>')
        dx = 0 if abs(x - cx) < 5 else (18 if x > cx else -18)
        anchor = "middle" if dx == 0 else ("start" if dx > 0 else "end")
        dy = -16 if y < cy - 60 else (24 if y > cy + 40 else 5)
        b.append(text(round(x + dx), round(y + dy), lab, "mono sub", 12, 500, anchor))
    b.append(f'<rect x="{cx-58}" y="{cy-18}" width="116" height="36" rx="6" fill="{t["ink"]}"/>')
    b.append(text(cx, cy + 5, "orchestrator", "mono", 13, 600, "middle", f'fill="{t["bg"]}"'))
    b.append(text(cx, 356, "fig. 01 — autonomous lab agent loop (RoboChemist)", "mono faint", 11, 400, "middle"))
    return svg(w, h, "Aradhya Rahul Pandey — Machine Learning Engineer", "\n".join(b), t)


# ---------------------------------------------------------------- metrics
METRICS = [
    ("91%", "plate-recognition accuracy", "YOLOv8 + EasyOCR · 2,000+ images"),
    ("−30%", "manual QA effort", "CI/CD · 85% line coverage"),
    ("2×", "faster study pipeline", "AURA · ~90s → ~45s"),
    ("25–30", "FPS real-time inference", "EchoMind · up from 5–12"),
]


def metrics(t):
    w, h = 1280, 168
    b = [grid(t, w, h)]
    pad, gap = 24, 16
    cw = (w - 2 * pad - 3 * gap) / 4
    for i, (big, lab, note) in enumerate(METRICS):
        x = pad + i * (cw + gap)
        b.append(f'<rect x="{x:.1f}" y="24" width="{cw:.1f}" height="120" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>')
        b.append(f'<rect x="{x:.1f}" y="24" width="4" height="120" rx="2" fill="{t["accent"]}"/>')
        b.append(text(round(x + 24), 84, big, "sans ink", 44, 700, extra='letter-spacing="-1"'))
        b.append(text(round(x + 24), 110, lab, "sans sub", 15, 500))
        b.append(text(round(x + 24), 130, note, "mono faint", 11))
    return svg(w, h, "Selected results: " + "; ".join(f"{m[0]} {m[1]}" for m in METRICS), "\n".join(b), t)


# ---------------------------------------------------------------- pipeline diagrams
def box(t, x, y, w, h, title, lines=(), strong=False):
    fill = t["ink"] if strong else t["card"]
    stroke = t["ink"] if strong else t["line"]
    tc = f'fill="{t["bg"]}"' if strong else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}"/>',
           text(x + 14, y + 26, title, "sans" + ("" if strong else " ink"), 15, 600, extra=tc)]
    for k, ln in enumerate(lines):
        out.append(text(x + 14, y + 46 + k * 17, ln, "mono" + ("" if strong else " faint"), 11,
                        extra=(f'fill="{t["accent_soft"]}"' if strong else "")))
    return "\n".join(out)


def arrow(t, x1, y1, x2, y2, delay=0.0):
    mid = (x1 + x2) / 2
    d = f"M {x1} {y1} C {mid} {y1}, {mid} {y2}, {x2} {y2}"
    return (f'<path d="{d}" class="edge"/>'
            f'<path d="{d}" class="flow" style="animation-delay:{delay:.2f}s"/>'
            f'<path d="M {x2-7} {y2-5} L {x2} {y2} L {x2-7} {y2+5}" stroke="{t["line"]}" stroke-width="1.5" fill="none"/>')


def header(t, w, fig, name, tagline):
    return "\n".join([
        text(32, 44, fig, "mono faint", 12, 500, extra='letter-spacing="1.5"'),
        text(32, 78, name, "sans ink", 26, 700, extra='letter-spacing="-.5"'),
        text(32, 102, tagline, "sans sub", 15),
    ])


def aura(t):
    w, h = 1280, 360
    b = [grid(t, w, h), header(t, w, "FIG. 02 — AURA", "AURA · AI study assistant",
                                "Raw PDF in, seven structured study artifacts out, in under 15 seconds.")]
    Y = 150
    b.append(box(t, 32, Y + 40, 150, 80, "PDF", ["raw lecture notes"]))
    b.append(box(t, 230, Y + 40, 210, 80, "Chunker", ["custom windows that fit", "BART's 1,024-token limit"]))
    b.append(box(t, 490, Y - 10, 240, 80, "Local GPU", ["bart-large-cnn", "flan-t5-base (fine-tuned)"]))
    b.append(box(t, 490, Y + 90, 240, 80, "Cloud LLM", ["concurrent via 3-thread", "ThreadPoolExecutor"]))
    b.append(box(t, 780, Y + 40, 200, 80, "Recombine", ["beam-search merge", "of chunk outputs"]))
    b.append(box(t, 1030, Y + 20, 218, 120, "7 artifacts", ["summaries · MCQs", "flashcards · flowcharts", "+ 3 more", "ROUGE up to +15%"], strong=True))
    b.append(arrow(t, 182, Y + 80, 230, Y + 80, 0))
    b.append(arrow(t, 440, Y + 80, 490, Y + 30, .4))
    b.append(arrow(t, 440, Y + 80, 490, Y + 130, .6))
    b.append(arrow(t, 730, Y + 30, 780, Y + 80, 1.0))
    b.append(arrow(t, 730, Y + 130, 780, Y + 80, 1.2))
    b.append(arrow(t, 980, Y + 80, 1030, Y + 80, 1.6))
    b.append(text(610, Y + 160 + 30, "parallel · ~90s → ~45s", "mono acc", 12, 600, "middle"))
    return svg(w, h, "AURA pipeline: PDF, chunker, local and cloud models in parallel, recombination, seven study artifacts",
               "\n".join(b), t)


def echomind(t):
    w, h = 1280, 360
    b = [grid(t, w, h), header(t, w, "FIG. 03 — ECHOMIND", "EchoMind · multimodal emotion intelligence",
                                "Text, face and voice signals fused in real time into one emotional read.")]
    Y = 140
    b.append(box(t, 32, Y, 280, 62, "Text", ["RoBERTa · GoEmotions 58K · F1 ≥ 0.65"]))
    b.append(box(t, 32, Y + 76, 280, 62, "Face", ["webcam · async thread · 25–30 FPS"]))
    b.append(box(t, 32, Y + 152, 280, 62, "Audio", ["speech signal features"]))
    b.append(box(t, 440, Y + 56, 260, 102, "Late fusion", ["weighted text / face / audio", "user-adjustable weights"], strong=True))
    b.append(box(t, 820, Y + 66, 170, 82, "FastAPI", ["serving layer"]))
    b.append(box(t, 1060, Y + 66, 188, 82, "Emotion", ["live prediction"]))
    for k in range(3):
        b.append(arrow(t, 312, Y + 31 + k * 76, 440, Y + 107, k * .3))
    b.append(arrow(t, 700, Y + 107, 820, Y + 107, 1.0))
    b.append(arrow(t, 990, Y + 107, 1060, Y + 107, 1.4))
    b.append(text(570, Y + 186, "text model published on Hugging Face Hub", "mono acc", 12, 600, "middle"))
    return svg(w, h, "EchoMind architecture: text, face and audio models feed a weighted late-fusion layer served by FastAPI",
               "\n".join(b), t)


def main():
    for name, fn in [("banner", banner), ("metrics", metrics), ("aura", aura), ("echomind", echomind)]:
        for theme, t in THEMES.items():
            (OUT / f"{name}-{theme}.svg").write_text(fn(t), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "SVGs to", OUT)


if __name__ == "__main__":
    main()
