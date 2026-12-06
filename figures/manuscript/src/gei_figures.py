
#!/usr/bin/env python3
"""
Generalized Epidemic Intelligence (GEI) -- Figures 1 and 2.

Manuscript: "Generalized Epidemic Intelligence: A Framework for AI-Assisted
Epidemiological Investigation" (Braga, Coelho, Laiate).

Reproducible, vector-first figure generation.
    * units: 1 data unit = 1 mm; both figures are 183 mm wide (double column)
    * outputs: PDF (TrueType embedded), SVG (editable <text>), PNG (600 dpi)

Two layout rules are enforced by the code rather than by eye:
    * every text block is measured at render time against its container;
    * every arrow path is sampled against every panel.
Overflow and collisions are reported by verify() instead of being shipped.

Conceptual constraints encoded in figure 1 (GEI is not a pipeline and not a
software architecture):
    * the five functional areas are linked to the orchestrator and never to each
      other, so no sequential reading path exists;
    * the areas sit inside a dashed group container, not inside modules;
    * the epidemiological question is the starting point irrespective of the
      interface through which it is posed -- natural language is an EpidBot
      implementation choice and appears only in figure 2;
    * the areas are a non-exhaustive set, and not every area is used in every
      investigation;
    * consolidation and reuse of procedural knowledge is a complementary,
      potential mechanism, not an outcome of every investigation.

Constraints encoded in figure 2 (EpidBot as an implementation of GEI):
    * four functional layers with the LLM orchestrator in a transversal,
      non-hierarchical position (double-headed links into every layer);
    * computational artefacts are selectively retained, not necessarily preserved;
    * Dreaming is the mechanism that consolidates procedural knowledge from the
      retained records of earlier investigations, and is conditional.

Usage:  python gei_figures.py [outdir]
Optional: GEI_FONT_DIR=/path/to/ttf-directory registers Arial-metric fonts
(Arimo, Liberation Sans) before the figure is built.
"""

from __future__ import annotations

import itertools
import json
import os
import sys

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import fontManager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

MM = 1.0 / 25.4                      # mm -> inch
PT_TO_MM = 25.4 / 72.0               # point -> mm

# --------------------------------------------------------------------------- #
# palette
# --------------------------------------------------------------------------- #
INK = "#1d2430"
MUTED = "#59636f"
HAIR = "#8b95a4"
NAVY = "#22304a"
ZONE_FC = "#fcfdfe"
IFACE = "#45546b"
IFACE_FC = "#eef1f5"

C_DATA = "#2f6f9f";  F_DATA = "#eaf1f7"
C_ANL = "#2e7d6b";   F_ANL = "#e7f2ee"
C_OUT = "#a2701c";   F_OUT = "#f8f0e2"
C_KNW = "#6a4f8c";   F_KNW = "#efeaf5"

FONT_STACK = ("Arial", "Helvetica", "Arimo", "Liberation Sans", "DejaVu Sans")


def pick_family() -> str:
    """First available font of the preferred stack (Arial-compatible metrics)."""
    names = {f.name for f in fontManager.ttflist}
    for cand in FONT_STACK:
        if cand in names:
            return cand
    return "DejaVu Sans"


_font_dir = os.environ.get("GEI_FONT_DIR", "").strip()
if _font_dir and os.path.isdir(_font_dir):
    import glob as _glob
    for _f in sorted(_glob.glob(os.path.join(_font_dir, "*.ttf"))):
        fontManager.addfont(_f)

FAMILY = pick_family()


# --------------------------------------------------------------------------- #
# canvas with measurement + self-verification
# --------------------------------------------------------------------------- #
class Figure:
    """A millimetre canvas with text measurement and layout self-checks."""

    def __init__(self, w_mm: float, h_mm: float, name: str = "figure") -> None:
        self.name = name
        self.W, self.H = float(w_mm), float(h_mm)
        plt.rcParams.update(
            {
                "font.family": FAMILY,
                "svg.fonttype": "none",      # keep <text> editable in SVG
                "pdf.fonttype": 42,          # TrueType, editable in PDF
                "ps.fonttype": 42,
                "axes.linewidth": 0.6,
                # Fixed salt for the identifiers matplotlib generates in SVG, so that
                # re-running the script does not produce a different SVG each time.
                "svg.hashsalt": "epidbot-gei",
            }
        )
        self.fig = plt.figure(figsize=(self.W * MM, self.H * MM))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, self.W)
        self.ax.set_ylim(self.H, 0)          # y grows downwards (top-down layout)
        self.ax.set_axis_off()
        self.ren = self.fig.canvas.get_renderer()
        self.boxes: dict[str, dict] = {}
        self.texts: list[dict] = []
        self.traces: list[list[tuple]] = []

    # ---------------- measurement ----------------
    def measure(self, s: str, size: float, weight: str = "normal", style: str = "normal"):
        """Width/height of a single line, in mm."""
        t = self.ax.text(0, 0, s, fontsize=size, fontweight=weight,
                         fontstyle=style, family=FAMILY)
        bb = t.get_window_extent(self.ren)
        t.remove()
        return bb.width / self.fig.dpi * 25.4, bb.height / self.fig.dpi * 25.4

    def wrap(self, s: str, size: float, max_w: float, weight: str = "normal",
             style: str = "normal") -> list[str]:
        """Greedy word wrap against a measured width budget."""
        out, cur = [], ""
        for word in s.split():
            cand = (cur + " " + word).strip()
            if not cur or self.measure(cand, size, weight, style)[0] <= max_w:
                cur = cand
            else:
                out.append(cur)
                cur = word
        if cur:
            out.append(cur)
        return out

    # ---------------- primitives ----------------
    def box(self, x, y, w, h, fc="#ffffff", ec=INK, lw=0.7, ls="-", r=2.0,
            z=2, kind="solid"):
        """Rounded rectangle. kind='zone' marks a group container (excluded
        from arrow-collision checks)."""
        patch = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                               linewidth=lw, edgecolor=ec, facecolor=fc,
                               linestyle=ls, zorder=z, mutation_aspect=1)
        self.ax.add_patch(patch)
        bid = f"b{len(self.boxes) + 1}"
        self.boxes[bid] = dict(x=float(x), y=float(y), w=float(w), h=float(h), kind=kind)
        return bid

    def label(self, x, y, text, size=6.4, weight="normal", style="normal",
              color=INK, ha="center", va="center", max_w=None, box=None,
              linespacing=1.25, z=6, bg=None):
        """Place a (wrapped) text block and record its measured bbox."""
        lines = self.wrap(text, size, max_w, weight, style) if max_w else [text]
        kw = dict(fontsize=size, fontweight=weight, fontstyle=style, color=color,
                  ha=ha, va=va, linespacing=linespacing, zorder=z, family=FAMILY)
        if bg:
            kw["bbox"] = dict(facecolor=bg, edgecolor="none", pad=0.9)
        t = self.ax.text(x, y, "\n".join(lines), **kw)
        bb = t.get_window_extent(self.ren)
        inv = self.ax.transData.inverted()
        x0, y0 = inv.transform((bb.x0, bb.y0))
        x1, y1 = inv.transform((bb.x1, bb.y1))
        self.texts.append(
            dict(text=" / ".join(lines), size=size, box=box,
                 bbox=(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))
        )
        return t

    def arrow(self, pts, color=INK, lw=0.7, ms=4.0, ls="-", heads="end", z=3):
        """Polyline arrow with a head (or heads) at the ends."""
        pts = [np.asarray(p, dtype=float) for p in pts]
        style = {"end": "-|>", "both": "<|-|>", "none": "-"}[heads]
        if len(pts) == 2:
            self.ax.add_patch(FancyArrowPatch(
                pts[0], pts[1], arrowstyle=style, mutation_scale=ms, lw=lw,
                color=color, shrinkA=0, shrinkB=0, linestyle=ls, zorder=z,
                joinstyle="miter", capstyle="butt"))
        else:
            self.ax.plot([p[0] for p in pts[:-1]], [p[1] for p in pts[:-1]],
                         color=color, lw=lw, ls=ls, zorder=z,
                         solid_capstyle="butt", dash_capstyle="butt")
            self.ax.add_patch(FancyArrowPatch(
                pts[-2], pts[-1], arrowstyle=style, mutation_scale=ms, lw=lw,
                color=color, shrinkA=0, shrinkB=0, linestyle=ls, zorder=z))
        self.traces.append([(float(p[0]), float(p[1])) for p in pts])

    # ---------------- verification ----------------
    @staticmethod
    def _hits_box(b, box, shrink=0.6) -> bool:
        x0, y0, x1, y1 = b
        bx0 = box["x"] + shrink; by0 = box["y"] + shrink
        bx1 = box["x"] + box["w"] - shrink; by1 = box["y"] + box["h"] - shrink
        return not (x1 <= bx0 or x0 >= bx1 or y1 <= by0 or y0 >= by1)

    def verify(self, tol=0.35) -> list[str]:
        """Return a list of layout problems (empty list == clean)."""
        issues = []
        # (1) text must sit inside its declared container
        for t in self.texts:
            if t["box"]:
                bx = self.boxes[t["box"]]
                x0, y0, x1, y1 = t["bbox"]
                if (x0 < bx["x"] - tol or y0 < bx["y"] - tol
                        or x1 > bx["x"] + bx["w"] + tol
                        or y1 > bx["y"] + bx["h"] + tol):
                    issues.append(f"OVERFLOW   '{t['text'][:52]}' escapes {t['box']}")
            else:  # free-standing text must not land on a solid panel
                for bid, bx in self.boxes.items():
                    if bx["kind"] == "solid" and self._hits_box(t["bbox"], bx):
                        issues.append(f"TEXT-IN-PANEL  '{t['text'][:52]}' overlaps {bid}")
        # (2) no text-over-text collisions
        for a, b in itertools.combinations(self.texts, 2):
            ax0, ay0, ax1, ay1 = a["bbox"]
            bx0, by0, bx1, by1 = b["bbox"]
            if not (ax1 <= bx0 or ax0 >= bx1 or ay1 <= by0 or ay0 >= by1):
                issues.append(f"TEXT-COLLISION  '{a['text'][:34]}' vs '{b['text'][:34]}'")
        # (3) arrow paths must not cross panels (endpoints are exempt)
        for path in self.traces:
            seg_len = [float(np.hypot(path[i + 1][0] - path[i][0],
                                      path[i + 1][1] - path[i][1]))
                       for i in range(len(path) - 1)]
            total = sum(seg_len) or 1.0
            run = 0.0
            for i, s in enumerate(seg_len):
                p0, p1 = np.array(path[i]), np.array(path[i + 1])
                for k in range(1, 24):
                    frac = k / 24.0
                    p = p0 + (p1 - p0) * frac
                    trip = (run + frac * s) / total
                    if not (0.06 < trip < 0.94):
                        continue
                    for bid, bx in self.boxes.items():
                        if bx["kind"] != "solid":
                            continue
                        if self._hits_box((p[0], p[1], p[0], p[1]), bx, shrink=0.8):
                            issues.append(f"ARROW-CROSS  segment {i} crosses {bid}")
                run += s
        return issues

    # ---------------- output ----------------
    def save(self, outdir: str, stem: str) -> dict:
        """Write the PDF, SVG and 600 dpi PNG of this figure and return their paths.

        No timestamp is written into the vector outputs, so the only remaining source
        of byte-level difference between two runs is the font actually used -- see the
        font stack in the module docstring and the note in README.md.
        """
        os.makedirs(outdir, exist_ok=True)
        paths = {}
        metadata = {
            "pdf": {"CreationDate": None, "ModDate": None},
            "svg": {"Date": None},
            "png": None,
        }
        for ext, dpi in (("pdf", None), ("svg", None), ("png", 600)):
            p = os.path.join(outdir, f"{stem}.{ext}")
            self.fig.savefig(p, dpi=dpi, facecolor="white", transparent=False,
                             metadata=metadata[ext])
            paths[ext] = p
        return paths


# --------------------------------------------------------------------------- #
# Figure 1 -- conceptual framework of Generalized Epidemic Intelligence
# --------------------------------------------------------------------------- #
AREA_TOP = (91, 24, 36, 12, "Integration of heterogeneous data sources")
AREA_LEFT = [(55.5, 40, 27, 13, "Access to scientific knowledge"),
             (55.5, 62, 27, 13, "Epidemiological analysis")]
AREA_RIGHT = [(126.5, 40, 27, 13, "Mathematical modeling"),
              (126.5, 62, 27, 13, "Visualization and reporting")]

ACTIVITIES = "interpretation \u00b7 planning \u00b7 coordination \u00b7 execution \u00b7 adaptation"


def figure1(outdir: str):
    """GEI conceptual framework: question -> orchestration -> response, with
    a non-sequential pool of five functional areas and an optional
    knowledge consolidation/reuse loop."""
    f = Figure(183, 116, "figure1")
    zone = f.box(38, 6, 108, 78, fc=ZONE_FC, ec=HAIR, lw=0.75,
                 ls=(0, (3.4, 2.4)), r=3.0, kind="zone")
    f.label(41, 10.6, "Automated and adaptive orchestration (LLM-based)",
            size=7.3, weight="bold", ha="left", box=zone)

    # --- orchestrator -------------------------------------------------------
    hub = f.box(76, 36, 30, 36, fc=NAVY, ec=NAVY, lw=0.7, r=2.4)
    f.label(91, 43.0, "LLM-based orchestrator", size=7.0, weight="bold",
            color="white", max_w=25.5, box=hub, linespacing=1.2)
    f.label(91, 58.0, ACTIVITIES, size=5.8, color="#d9e1ee", max_w=25.5,
            box=hub, linespacing=1.35)

    # --- five functional areas, each linked to the hub only -----------------
    for cx, cy, w, h, txt in [AREA_TOP] + AREA_LEFT + AREA_RIGHT:
        nid = f.box(cx - w / 2, cy - h / 2, w, h, fc="#ffffff", ec="#7d8797",
                    lw=0.65, r=2.0)
        f.label(cx, cy, txt, size=6.4, max_w=w - 4.6, box=nid, linespacing=1.22)

    f.arrow([(91, 36), (91, 30)], color="#7d8797", lw=0.65, ms=3.2, heads="both")
    for cy in (40, 62):
        f.arrow([(76, cy), (69, cy)], color="#7d8797", lw=0.65, ms=3.2, heads="both")
        f.arrow([(106, cy), (113, cy)], color="#7d8797", lw=0.65, ms=3.2, heads="both")

    # --- starting question --------------------------------------------------
    q = f.box(3, 30, 31, 34, fc=IFACE_FC, ec=IFACE, lw=0.7, r=2.6)
    f.label(18.5, 37.5, "Epidemiological question", size=7.0, weight="bold",
            max_w=26, box=q, linespacing=1.2)
    f.label(18.5, 51.5, "Starting point of the investigation, independent of the interface through which it is posed",
            size=5.9, color=MUTED, max_w=26, box=q)
    f.arrow([(34, 51), (76, 51)], color=IFACE, lw=0.75, ms=4.2)

    # --- integrated analytical response ------------------------------------
    r = f.box(150, 34, 30, 30, fc="#e9f2f4", ec="#2f6f7f", lw=0.75, r=2.6)
    f.label(165, 40.6, "Integrated analytical response", size=6.9, weight="bold",
            max_w=25, box=r, linespacing=1.2)
    f.label(165, 52.0, "Results, visualizations and interpretations produced according to the epidemiological question",
            size=5.7, color="#3f5f68", max_w=25.5, box=r)
    f.arrow([(106, 48.5), (150, 48.5)], color="#2f6f7f", lw=0.75, ms=4.0)
    f.label(128, 48.5, "produces", size=5.5, color="#2f6f7f", bg=ZONE_FC)
    f.arrow([(150, 53.5), (106, 53.5)], color=MUTED, lw=0.7, ms=3.8,
            ls=(0, (3.0, 2.0)))
    f.label(128, 53.5, "re-evaluated during execution", size=5.5, color=MUTED,
            bg=ZONE_FC)

    # --- disclaimer on composition ----------------------------------------
    f.label(91, 78.0,
            "Non-exhaustive set of functional areas: resources are composed according "
            "to the objectives of the investigation, and not every area is used in "
            "every investigation.",
            size=5.9, color=MUTED, max_w=95, box=zone, linespacing=1.3)

    # --- knowledge consolidation and reuse (complementary, potential) ------
    k = f.box(48, 90, 86, 20, fc="#f6f4f9", ec=C_KNW, lw=0.7,
              ls=(0, (2.6, 1.8)), r=2.4)
    f.label(91, 94.6, "Knowledge consolidation and reuse", size=6.8,
            weight="bold", color="#4b3663", max_w=80, box=k)
    f.label(91, 101.5,
            "Complementary and potential mechanism: procedural knowledge consolidated from the "
            "record of some investigations can be reused to orchestrate later ones; it is not an "
            "outcome of every investigation",
            size=5.7, color="#55406f", max_w=80, box=k, linespacing=1.25)
    f.arrow([(91, 84), (91, 90)], color=C_KNW, lw=0.7, ms=3.6,
            ls=(0, (2.6, 1.8)), heads="both")
    f.label(88.5, 87.0, "reused across investigations", size=5.6, color=MUTED,
            ha="right")

    issues = f.verify()
    paths = f.save(outdir, "figure1_gei_framework")
    return f, paths, issues


# --------------------------------------------------------------------------- #
# Figure 2 -- EpidBot architecture
# --------------------------------------------------------------------------- #
LAYERS = [
    (20, "Data access", C_DATA, F_DATA,
     "Surveillance systems \u00b7 international repositories",
     "Climate \u00b7 genomic \u00b7 geographic reference data"),
    (40, "Analytical execution", C_ANL, F_ANL,
     "Statistical analysis \u00b7 mathematical modeling",
     "Registered tools \u00b7 dynamic Python and SQL execution"),
    (60, "Visual and spatial outputs", C_OUT, F_OUT,
     "Statistical graphics \u00b7 maps",
     "Dashboards \u00b7 reports"),
    (80, "Scientific knowledge", C_KNW, F_KNW,
     "Public health guidance \u00b7 scientific literature",
     "Methodological documentation \u00b7 reusable analytical skills"),
]


def figure2(outdir: str):
    """EpidBot implementation: four functional layers, an LLM orchestrator
    traversing them, the artefact/context side, Dreaming, and the
    transversal requirements."""
    f = Figure(183, 138, "figure2")

    # --- four functional layers -------------------------------------------
    for y, name, accent, fill, c1, c2 in LAYERS:
        lid = f.box(78, y, 100, 16, fc=fill, ec=accent, lw=0.8, r=2.2)
        f.box(80, y + 2.6, 4.4, 10.8, fc=accent, ec=accent, lw=0, r=2.2, z=3)
        f.label(87.5, y + 8, name, size=7.0, weight="bold", color=accent,
                ha="left", max_w=22, box=lid, linespacing=1.15)
        f.label(112, y + 6.2, c1, size=6.1, color=INK, ha="left", max_w=62, box=lid)
        f.label(112, y + 11.4, c2, size=6.1, color=INK, ha="left", max_w=62, box=lid)

    # --- orchestrator (transversal) ---------------------------------------
    hub = f.box(46, 20, 24, 76, fc=NAVY, ec=NAVY, lw=0.7, r=2.4)
    f.label(58, 30.5, "LLM-based orchestrator", size=7.0, weight="bold",
            color="white", max_w=20.5, box=hub, linespacing=1.2)
    f.label(58, 52.0,
            "selects and coordinates the resources of the four layers according "
            "to the needs of the investigation",
            size=5.7, color="#d9e1ee", max_w=20.5, box=hub, linespacing=1.38)
    f.label(58, 88.0, "adaptive composition per investigation", size=5.5, style="italic",
            color="#aebbcd", max_w=20.5, box=hub)

    for y, *_ in LAYERS:
        f.arrow([(70, y + 8), (78, y + 8)], color="#7d8797", lw=0.65, ms=3.2,
                heads="both")

    # --- interaction and context ------------------------------------------
    a1 = f.box(3, 20, 31, 38, fc=IFACE_FC, ec=IFACE, lw=0.7, r=2.6)
    f.label(18.5, 27.0, "Natural-language interaction", size=7.1, weight="bold",
            max_w=26.5, box=a1, linespacing=1.2)
    f.label(18.5, 38.5, "Questions, instructions and clarifications in free text",
            size=5.8, color=MUTED, max_w=27, box=a1)
    f.label(18.5, 49.0, "Answers, analytical results and artifacts returned to the user",
            size=5.8, color=MUTED, max_w=27, box=a1)

    a2 = f.box(3, 62, 31, 34, fc=IFACE_FC, ec=IFACE, lw=0.7, r=2.6)
    f.label(18.5, 69.0, "Context management and analytical artifacts", size=7.1,
            weight="bold", max_w=26.5, box=a2, linespacing=1.2)
    f.label(18.5, 80.0, "Session context, methodological choices and conversation state",
            size=5.7, color=MUTED, max_w=27, box=a2)
    f.label(18.5, 90.5,
            "Artifacts produced during the investigation; retention is selective, not automatic",
            size=5.7, color=MUTED, max_w=27, box=a2)

    f.arrow([(34, 38), (46, 38)], color=IFACE, lw=0.75, ms=4.0)
    f.label(40, 35.0, "questions", size=5.5, color=IFACE)
    f.arrow([(46, 80), (34, 80)], color=IFACE, lw=0.75, ms=4.0)
    f.label(40, 77.0, "results", size=5.5, color=IFACE)

    # --- Dreaming ----------------------------------------------------------
    d = f.box(78, 100, 100, 16, fc="#f6f4f9", ec=C_KNW, lw=0.7,
              ls=(0, (2.6, 1.8)), r=2.4)
    f.label(87.5, 108.0, "Dreaming", size=7.0, weight="bold", color="#4b3663",
            ha="left", max_w=17, box=d)
    f.label(108, 108.0,
            "Mechanism that consolidates procedural knowledge from the retained records of earlier "
            "investigations, as reusable analytical skills; conditional, not automatic",
            size=6.0, color="#55406f", ha="left", max_w=66, box=d, linespacing=1.28)
    f.arrow([(128, 100), (128, 96)], color=C_KNW, lw=0.7, ms=3.6,
            ls=(0, (2.6, 1.8)), heads="both")

    # --- transversal requirements -----------------------------------------
    bar = f.box(3, 122, 175, 12, fc="#f2f3f5", ec="#7a8494", lw=0.65,
                ls=(0, (3.0, 2.2)), r=2.0, kind="zone")
    f.label(90.5, 128.0,
            "Transversal requirements across all layers and interactions: "
            "transparency \u00b7 traceability \u00b7 security \u00b7 governance",
            size=6.4, color="#39424f", max_w=168, box=bar)

    issues = f.verify()
    paths = f.save(outdir, "figure2_epidbot_architecture")
    return f, paths, issues


# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    outdir = sys.argv[1] if len(sys.argv) > 1 else "figures"
    report = {}
    for fn in (figure1, figure2):
        fig, paths, issues = fn(outdir)
        report[fn.__name__] = dict(paths=paths, issues=issues,
                                   size_mm=[fig.W, fig.H])
    print(json.dumps(report, indent=2))
    bad = sum(len(v["issues"]) for v in report.values())
    print("TOTAL ISSUES:", bad)
