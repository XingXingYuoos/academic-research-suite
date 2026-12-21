# Gallery-Guided Scientific Figure Workflow (Embedded Figure Gallery + Academic Visual Craft)

This guide defines the mandatory two-stage workflow for creating or revising scientific figures inside this self-contained skill: **Stage 1** retrieves visual layout and encoding exemplars from the **built-in** `figure_gallery/` engine (284 curated previews across 10 plot types, zero external dependencies) for human preference selection, and **Stage 2** translates the selected reference bundle into publication-grade code adhering strictly to Academic Visual Craft typography, palettes, geometry, and automated collision auditing.

## Built-In Self-Contained Architecture

- **Zero external install required**: the Python standard-library engine, web gallery UI, candidate index, and all 284 minimal preview images live directly inside `figure_gallery/` within this skill.
- **Unified CLI entrypoint**: run `python scripts/figure_gallery.py <subcommand>` from the skill root (or by full path to `scripts/figure_gallery.py`).
- **Optional external upgrade**: if you later download a separate 16k+ `full-public` asset pack, pass `--kb-root <path>` or set `ACADEMIC_SUITE_FIGURE_KB_ROOT=<path>` without altering the skill files.
- **Resource hygiene**: on memory-constrained laptops, use `--limit 20` when serving the local gallery and offload heavy data aggregation, batch rendering, and LaTeX builds to a remote compute host when available.

## Built-In Paths and Plot Types

- **CLI**: `python scripts/figure_gallery.py`
- **Embedded KB root**: `figure_gallery/`
- **Candidate index**: `figure_gallery/data/reference_candidate_index.json` (284 curated candidates)
- **Global preferences**: `figure_gallery/data/reference_global_preferences.json`
- **Preview images**: `figure_gallery/assets/packs/minimal/previews/` (all 284 PNG previews bundled offline)
- **Reference sessions**: `figure_gallery/outputs/reference_sessions/`

Supported plot types (`284` built-in candidates):
`bar_chart`, `benchmark_performance`, `box_violin_distribution`, `embedding_plot`, `heatmap_matrix`, `line_chart`, `microscopy_panel`, `multi_panel_figure`, `scatter_plot`, `spatial_map`.

---

## Stage 1: Visual Reference Retrieval and Human Preference Selection

Always run Stage 1 before drafting or refactoring plotting code for statistical figures, multi-panel results, or visual redesigns.

1. **Query matching plot types and candidate counts before reading individual references**:
   ```bash
   python scripts/figure_gallery.py query --task "<concise scientific figure description>"
   ```
2. **Generate visible candidates for human inspection**:
   ```bash
   python scripts/figure_gallery.py gallery --plot-type <plot_type> --task "<concise scientific figure description>" --limit 30 --serve
   ```
   - Use `--limit 20` when iterating rapidly.
   - Omit `--serve` in headless environments (or when an agent inspects `figure_gallery/assets/packs/minimal/previews/` directly) to generate the session JSON without starting a local HTTP server.
3. **Record human preferences explicitly**:
   ```bash
   python scripts/figure_gallery.py prefer --session <session_id> --like <ID> --reject <ID> --select <ID>
   ```
   Preference semantics:
   - `like`: useful for this specific task or `plot_type`.
   - `reject`: unsuitable for this specific task or `plot_type`.
   - `select`: chosen exemplar(s) to guide the current figure implementation.
   - `global_like`: generally preferred across tasks.
   - `global_reject`: permanently hidden from subsequent generated sessions.
   - Local preferences preserve `plot_type`; global preferences apply cross-task.
4. **Export the selected reference bundle**:
   ```bash
   python scripts/figure_gallery.py bundle --session <session_id> --copy-scripts
   ```
5. **Inspect the exported bundle** (`selected_references`, layout hierarchy, facet structure, annotation placement, and visual preview PNGs) before writing or revising code.

---

## Stage 2: Style Translation, Implementation, and Automated Audit

Treat the selected reference bundle as a **structural and visual-encoding exemplar**, while enforcing **Academic Visual Craft** and **Owner Paper Taste** as the final style authority. If a retrieved exemplar uses neon primaries, default sans-serif fonts, boxed legends, or low-contrast thin hairlines, override those traits during code generation.

1. **Load style references**:
   - Statistical plots: [palettes-and-typography.md](palettes-and-typography.md) and [chart-archetypes.md](chart-archetypes.md).
   - Conceptual/architecture schematics: [schematic-diagrams.md](schematic-diagrams.md) and [owner-paper-taste.md](owner-paper-taste.md) (Guardrail 1).
2. **Enforce non-negotiable visual rules via `../scripts/academic_plot_kit.py`**:
   - Call `apply_academic_style()` before figure creation.
   - Pure `#FFFFFF` canvas, low-saturation Morandi/jewel palette (`WCAG >= 4.5:1` for lines and text), subtle `#E2E2E2` grids, `#404040` spines, zero neon primaries (`#FF0000`, `#00FF00`, `#0000FF`).
   - Regular-weight **Times / Nimbus Roman / STIXGeneral / DejaVu Serif** (`mathtext.fontset = "stix"`), with bold strictly reserved for inner panel tags `(a)–(d)` or explicit statistical highlights.
   - Author at exact target print column width (`3.3125 in` single-column, `7.00–7.16 in` double-column).
   - Place shared legends top-centered and frameless (`frameon=False`, `loc="lower center"`, `bbox_to_anchor=(0.5, 1.02)`).
   - Never reuse the same `(color, marker)` pair for two distinct semantic entities within one multi-panel figure.
   - Embed TrueType fonts cleanly (`pdf.fonttype = 42`, `ps.fonttype = 42`, `svg.fonttype = "none"`).
   - For technical schematics (`Fig 1` / `Fig 2`): limit to `<= 4` core semantic colors, typeset all equations horizontally (never rotated/vertical), and draw explicit `Path A vs. Path B` protocol fork boxes when mutually exclusive regimes exist.
3. **Never fabricate or hand-transcribe numbers**:
   - Read plotted series directly from verified JSON, CSV, or NPZ evaluation artifacts (or explicitly label synthetic data when building templates).
4. **Run automated layout & collision audit before export**:
   - Execute `audit_figure(fig)` from `../scripts/academic_plot_kit.py` after `fig.canvas.draw()`, resolve all reported clipping, text/legend overlap, aspect-ratio, or contrast warnings, and export dual vector + raster outputs (`PDF` + `600 DPI PNG`) via `save_publication_figure()`.
5. **Visually inspect rendered previews**:
   - Open the rendered PNG/PDF image and confirm clean margins, non-overlapping annotations, readable grayscale separation, and exact numerical agreement with the manuscript text and tables.

---

## Validation Smoke Test

Whenever the embedded gallery engine or preferences are modified, validate with:

```bash
python scripts/verify_suite.py
python scripts/figure_gallery.py gallery --plot-type embedding_plot --limit 20 --serve
python scripts/figure_gallery.py prefer --session <session_id> --like E01 --select E02
python scripts/figure_gallery.py bundle --session <session_id>
```

Success requires all 284 preview PNGs present, visible candidate rendering with stable IDs, persisted local/global preferences, exclusion of `global_reject` entries in later sessions, and a valid exported bundle.
