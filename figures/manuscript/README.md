# Figures 1 and 2 — manuscript artwork

Manuscript: **Generalized Epidemic Intelligence: A Framework for AI-Assisted
Epidemiological Investigation**
Joyce Figueiró Braga, Flávio Codeço Coelho, Beatriz Laiate

Target journal: *Nature Machine Intelligence*. The manuscript is typeset with the
LaTeX `article` class, and both figures are built at **183 mm** width (double
column). Portuguese version: [LEIAME.md](LEIAME.md).

---

## 1. What is in this folder

| File | Content |
| --- | --- |
| `figure1_gei_framework.pdf/.svg/.png` | Figure 1 — conceptual framework of Generalized Epidemic Intelligence |
| `figure2_epidbot_architecture.pdf/.svg/.png` | Figure 2 — EpidBot architecture as an implementation of GEI |
| `src/gei_figures.py` | the single source of both figures |
| `src/requirements.txt` | the whole dependency set (matplotlib and numpy) |
| `verification/layout_report.txt` | machine-checked layout report for the shipped files |
| `MANIFEST.csv` | inventory of every file above, and whether the manuscript uses it |

Three formats ship for each figure and nothing else: **PDF** (vector, TrueType
embedded, no raster objects), **SVG** (text kept as `<text>`, editable in
Illustrator or Inkscape) and **PNG** (600 dpi, 4322 px wide). No additional
versions — no single-column variant, no greyscale variant — are produced at this
stage.

## 2. Reproduction

```bash
pip install -r figures/manuscript/src/requirements.txt
python figures/manuscript/src/gei_figures.py figures/manuscript
```

The script takes one optional argument, the output directory, and prints a JSON
report with, for each figure, the canvas size, the three output paths and the list
of layout problems found. A clean run ends with `TOTAL ISSUES: 0`.

Fonts: the stack is `Arial → Helvetica → Arimo → Liberation Sans → DejaVu Sans`.
Arial-metric faces are not distributed here; if you have one, point the script at
its directory and it is registered before the figure is built:

```bash
GEI_FONT_DIR=/path/to/ttf/directory python figures/manuscript/src/gei_figures.py out/
```

Without that variable the script falls back to DejaVu Sans, which is *wider* than
Arial at the same point size. The layout was verified under both faces: the
fallback case is the conservative one, so a figure that fits in DejaVu Sans also
fits in Arial. The shipped files were rendered with Liberation Sans.

## 3. What is checked before the files are written

Layout by eye does not catch a label that leaks out of its panel by 1 mm. Every
text block is therefore measured at render time against the box it was declared
in, and every arrow is sampled along its path against every panel:

| Check | What it rejects |
| --- | --- |
| `OVERFLOW` | a text block that escapes its container |
| `TEXT-IN-PANEL` | free-standing text that lands on a solid panel |
| `TEXT-COLLISION` | two text blocks that overlap |
| `ARROW-CROSS` | an arrow that crosses a panel it does not connect |

`verify()` returns the list of problems and the run fails loudly rather than
shipping a figure with text on top of a border. The last clean run is archived in
`verification/layout_report.txt`.

## 4. The conceptual constraints, and where they live

Figures of a framework tend to acquire meaning they were never meant to carry: a
row of boxes reads as a pipeline, and a stack of boxes reads as software
architecture. The constraints below are therefore encoded in the geometry, not
only in the wording.

### Figure 1 — GEI is a framework, not a pipeline

| Constraint | How the figure expresses it |
| --- | --- |
| The epidemiological question is the starting point | single entry arrow from the question panel into the orchestration zone |
| Orchestration is automated and adaptive | the zone is a dashed group container labelled with the property, not a stage; adaptation is named among the orchestration activities and repeated as a return arrow (`re-evaluated during execution`) |
| Five functional areas, non-exhaustive | the areas are linked to the orchestrator and **never to one another**, so no sequential reading path exists |
| The areas are not software modules | they sit inside the dashed group container as a pool, with no ports, calls or ordering |
| Domains are composed according to the investigation | the caption inside the zone states that not every area is used in every investigation |
| Results are integrated, not concatenated | the response panel carries results, visualizations **and** interpretations |
| Knowledge consolidation is complementary and potential | dashed panel, dashed double-headed link, and text stating that it is not an outcome of every investigation |
| The interface is not part of the framework | the question panel says the starting point is *independent of the interface through which it is posed*; natural language appears only in Figure 2 |

### Figure 2 — EpidBot is one implementation

| Constraint | How the figure expresses it |
| --- | --- |
| Four functional layers | four bands with a coloured spine, in the order given in the manuscript |
| The orchestrator is transversal, not hierarchical | a vertical column that spans the four bands, with a double-headed link into each one — it draws resources, it does not sit above them |
| Layer capabilities are documented, not invented | each band lists its representative examples (surveillance systems, reference repositories, climate, genomic and geographic reference data; statistical analysis, mathematical modeling, registered tools, dynamic Python and SQL execution; statistical graphics, maps, dashboards, reports; public health guidance, literature, methodological documentation, reusable analytical skills) |
| Natural-language interaction is an implementation choice | it appears here, on the interaction side, and nowhere in Figure 1 |
| Artefacts are not necessarily preserved | the context panel says retention is selective, not automatic |
| Dreaming consolidates procedural knowledge | a dashed panel fed by the retained records of earlier investigations, explicitly conditional |
| Reusable knowledge is not guaranteed | Dreaming feeds the scientific-knowledge layer and the orchestrator; nothing in the figure asserts that every investigation produces it |

## 5. Typography

Body text runs at 5.7–6.4 pt, panel titles at 6.8–7.3 pt, at final size. Line
weights are 0.65–0.8 pt. The palette separates functional domains (data, analysis,
outputs, knowledge) without relying on hue alone: each panel is also labelled in
text, so the figures survive greyscale reproduction.
