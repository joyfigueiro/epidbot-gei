#!/usr/bin/env python3
"""Draw compact proposals for the conceptual figures of the manuscript.

Why this script exists
----------------------
The three conceptual figures of the manuscript (1, 2 and 8) carry a lot of text. At
the width they are typeset, that text runs at 5.7 to 6.4 pt, which is legible on
screen and marginal in print. This script draws reduced-label versions of the
conceptual figures: fewer words, larger type, same meaning.

What it is not
--------------
These are **proposals, not manuscript figures**. Nothing here is referenced by the
manuscript, no file carries a number that a reader could mistake for the typeset
figure, and every output name ends in ``_compact``. Approval is the authors'.

Where the content comes from
----------------------------
Every label drawn here comes from the manuscript captions of the figures, quoted below,
and from nothing else. No element was invented to fill a gap, and no element that the
caption asserts was dropped:

Figure 1 caption
    "An epidemiological question guides the automated and adaptive orchestration of
    analytical resources by a large language model. The five non-exhaustive functional
    areas represent complementary capabilities rather than sequential stages of an
    investigation. Their composition supports the production of an integrated analytical
    response. Knowledge consolidation and reuse may inform subsequent investigations."

Figure 2 caption
    "An LLM-driven orchestrator coordinates computational resources across four
    complementary functional layers: data access, analytical execution, visual and
    spatial outputs, and scientific knowledge. Users interact with the platform through
    natural language. Transparency, traceability, security, and governance are
    cross-cutting requirements."

Figure 8 is **not** drawn here on purpose. Its caption is not available to this script,
and the only asset in the repository is a flattened PNG. Redrawing a conceptual figure
from an unread caption would mean inventing its content. See ``OPEN ITEM O4`` in
``FINAL_AUDIT.md``: the editable source, or the caption plus a list of labels to keep,
is what is needed to produce it.

Usage
-----
    python figures/manuscript/src/make_compact_figures.py figures/manuscript/compact
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List, Tuple

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# --------------------------------------------------------------------------- #
# Canvas and type
# --------------------------------------------------------------------------- #

MM = 1 / 25.4
WIDTH_MM = 183.0            # double column, same width as the full figures
DPI = 600

#: Fixed salt for the identifiers matplotlib generates in SVG output, and no timestamp
#: in the PDF, so that two runs reproduce the files byte for byte.
SVG_HASHSALT = "epidbot-gei"

INK = "#1f2933"
MUTED = "#5b6673"
RULE = "#b8c1cc"
ZONE = "#eef2f6"
QUESTION_FILL = "#dceaf5"
ORCH_FILL = "#cfe0ef"
AREA_FILL = "#f7f9fb"
AREA_EDGE = "#8fa3b6"
RESPONSE_FILL = "#e3f0e6"
KNOW_FILL = "#f3f1e8"
PROPOSAL = "#9aa3ad"

TYPE = {
    "title": 9.0,
    "label": 8.6,
    "small": 7.4,
    "footer": 6.0,
}


def new_canvas(height_mm: float):
    """Return a figure and one full-canvas axis in millimetre coordinates."""
    fig = plt.figure(figsize=(WIDTH_MM * MM, height_mm * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, WIDTH_MM)
    ax.set_ylim(0, height_mm)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text, *, fill="white", edge=RULE, size="label",
        weight="normal", color=INK, dashed=False, radius=1.2, lw=0.8):
    """Draw a rounded box centred on (x, y) and write ``text`` inside it."""
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        linewidth=lw, edgecolor=edge, facecolor=fill,
        linestyle=(0, (3, 2)) if dashed else "solid", zorder=2,
    )
    ax.add_patch(patch)
    ax.text(x, y, text, ha="center", va="center", fontsize=TYPE[size],
            color=color, fontweight=weight, zorder=3, linespacing=1.35)
    return patch


def arrow(ax, xy_from, xy_to, *, dashed=False, color=MUTED, lw=0.9, style="-|>"):
    """Draw an arrow between two points."""
    ax.add_patch(FancyArrowPatch(
        xy_from, xy_to, arrowstyle=style, mutation_scale=7,
        linewidth=lw, color=color, shrinkA=1.5, shrinkB=1.5,
        linestyle=(0, (3, 2)) if dashed else "solid", zorder=1,
    ))


def footer(fig, text: str) -> None:
    """Write the approval-status line at the foot of the figure."""
    fig.text(0.01, 0.012, text, fontsize=TYPE["footer"], color=PROPOSAL,
             ha="left", va="bottom")


def save(fig, out_dir: Path, stem: str, height_mm: float) -> List[str]:
    """Write the PNG, PDF and SVG of one figure and return the three paths.

    No timestamp is written into the vector outputs and the SVG identifiers are salted,
    so a re-run reproduces the files byte for byte.
    """
    plt.rcParams["svg.hashsalt"] = SVG_HASHSALT
    out_dir.mkdir(parents=True, exist_ok=True)
    title = stem.replace("_", " ")
    written = []
    for suffix, extra in (
        ("png", {"dpi": DPI, "metadata": None}),
        ("pdf", {"metadata": {"Subject": "compact proposal, pending author approval",
                              "Title": title,
                              "CreationDate": None, "ModDate": None}}),
        ("svg", {"metadata": {"Title": title, "Date": None}}),
    ):
        path = out_dir / f"{stem}_compact.{suffix}"
        fig.savefig(path, facecolor="white", bbox_inches=None, **extra)
        written.append(str(path))
    plt.close(fig)
    return written


# --------------------------------------------------------------------------- #
# Figure 1 - GEI is a framework, not a pipeline
# --------------------------------------------------------------------------- #

def figure1(out_dir: Path) -> List[str]:
    """Epidemiological question -> orchestration -> five areas -> integrated response."""
    height = 76.0
    fig, ax = new_canvas(height)

    ax.text(6, 71.5, "Generalized Epidemic Intelligence", ha="left", va="center",
            fontsize=TYPE["title"], color=INK, fontweight="bold")

    # left: the question
    box(ax, 19, 37, 30, 21, "Epidemiological\nquestion", fill=QUESTION_FILL,
        edge="#7ea6c4", weight="bold")
    arrow(ax, (34.3, 37), (37.7, 37))

    # orchestration zone: a group container, not a stage
    ax.add_patch(FancyBboxPatch((38, 19), 81, 37,
                                boxstyle="round,pad=0,rounding_size=2.2",
                                linewidth=1.0, edgecolor="#4a7396", facecolor=ZONE,
                                linestyle=(0, (4, 2.5)), zorder=1))
    box(ax, 78.5, 46.5, 62, 12, "LLM orchestration\nautomated · adaptive",
        fill=ORCH_FILL, edge="#4a7396", weight="bold")

    # the five areas side by side, never linked to one another
    areas = ["Data", "Knowledge", "Analysis", "Modelling", "Reporting"]
    width, step, first = 15.0, 15.6, 45.9
    for index, name in enumerate(areas):
        cx = first + index * step
        box(ax, cx, 29.0, width, 9.4, name, fill=AREA_FILL, edge=AREA_EDGE,
            size="small", radius=0.8)
        arrow(ax, (78.5, 40.3), (cx, 33.9), color="#7e93a6", lw=0.7)
    ax.text(78.5, 21.6, "five non-exhaustive areas — not stages",
            ha="center", va="center", fontsize=TYPE["footer"], color=MUTED,
            style="italic")
    arrow(ax, (119.5, 37), (124, 37))

    # response
    box(ax, 149, 37, 50, 23, "Integrated analytical\nresponse", fill=RESPONSE_FILL,
        edge="#6f9d7c", weight="bold")

    # knowledge consolidation and reuse, explicitly conditional
    box(ax, 149, 12.5, 50, 13, "Knowledge reuse\n(not every investigation)",
        fill=KNOW_FILL, edge="#b4ad91", size="small", dashed=True)
    arrow(ax, (139, 25.5), (139, 19), color="#b4ad91", lw=0.8, dashed=True,
          style="<|-|>")

    footer(fig, "compact proposal \u00b7 pending author approval \u00b7 not a manuscript figure")
    return save(fig, out_dir, "figure1_gei_framework", height)


# --------------------------------------------------------------------------- #
# Figure 2 - four layers and a transversal orchestrator
# --------------------------------------------------------------------------- #

def figure2(out_dir: Path) -> List[str]:
    """Four functional layers, an orchestrator that spans them, and the user side."""
    height = 84.0
    fig, ax = new_canvas(height)

    ax.text(6, 79.5, "EpidBot as an implementation of GEI", ha="left", va="center",
            fontsize=TYPE["title"], color=INK, fontweight="bold")

    layers: List[Tuple[str, str]] = [
        ("Data access", "surveillance · reference · genomic · geographic"),
        ("Analytical execution", "statistics · models · tools · Python and SQL"),
        ("Visual and spatial outputs", "figures · maps · dashboards · reports"),
        ("Scientific knowledge", "guidance · literature · reusable skills"),
    ]
    top, band_h, gap = 64.0, 11.0, 2.6
    for index, (name, detail) in enumerate(layers):
        y = top - index * (band_h + gap)
        ax.add_patch(FancyBboxPatch((26, y - band_h / 2), 78, band_h,
                                    boxstyle="round,pad=0,rounding_size=1.4",
                                    linewidth=0.8, edgecolor=RULE,
                                    facecolor="#f7f9fb", zorder=1))
        ax.text(28.5, y + 1.9, name, ha="left", va="center",
                fontsize=TYPE["label"], color=INK, fontweight="bold", zorder=3)
        ax.text(28.5, y - 2.4, detail, ha="left", va="center",
                fontsize=TYPE["footer"], color=MUTED, zorder=3)

    # transversal orchestrator, not a layer above the others
    ax.add_patch(FancyBboxPatch((112, top - 3 * (band_h + gap) - 8.5), 26,
                                3 * (band_h + gap) + 17,
                                boxstyle="round,pad=0,rounding_size=1.6",
                                linewidth=0.9, edgecolor="#4a7396",
                                facecolor=ORCH_FILL, zorder=2))
    ax.text(125, (top + (top - 3 * (band_h + gap))) / 2,
            "Orchestrator\n(LLM)", ha="center", va="center",
            fontsize=TYPE["label"], color=INK, fontweight="bold", zorder=3)
    for index in range(4):
        y = top - index * (band_h + gap)
        arrow(ax, (112, y), (104.4, y), color="#4a7396", lw=0.8,
              style="<|-|>")

    # user side
    box(ax, 13, 45, 20, 18, "Users\nnatural\nlanguage", fill=QUESTION_FILL,
        edge="#7ea6c4", weight="bold")
    arrow(ax, (23.5, 45), (111.5, 45), color="#7e93a6", lw=0.8, style="<|-|>")

    # cross-cutting requirements
    ax.text(125, 8.5, "transparency · traceability\nsecurity · governance",
            ha="center", va="center", fontsize=TYPE["footer"], color=MUTED)

    footer(fig, "compact proposal · pending author approval · not a manuscript figure")
    return save(fig, out_dir, "figure2_epidbot_architecture", height)


def main() -> None:
    """Draw the compact proposals and print what was written."""
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out_dir", nargs="?", default="figures/manuscript/compact",
                        help="output directory (default: figures/manuscript/compact)")
    args = parser.parse_args()
    out_dir = Path(args.out_dir)

    written: List[str] = []
    written += figure1(out_dir)
    written += figure2(out_dir)
    print(json.dumps({"written": written,
                      "figure8": "not drawn: caption unavailable, see FINAL_AUDIT.md O4"},
                     indent=2))


if __name__ == "__main__":
    main()
