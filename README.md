# Academic Research Suite

<p align="center"><strong>A self-contained, end-to-end Agent Skill for top-venue scientific research: Gate-0 dialectical framing, pre-registered experiments, surgical prose, ACL Main 7-Gate survey audits, built-in 284-preview visual figure gallery, publication-grade Matplotlib &amp; booktabs LaTeX toolkits, and 500-case ICLR Reviewer/AC rebuttal simulation.</strong></p>

<p align="center">
  <a href="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-006450.svg"></a>
  <img alt="Self-Contained Skill" src="https://img.shields.io/badge/Agent--Skill-Self--Contained-0D7DBA.svg">
  <img alt="284 Offline Previews" src="https://img.shields.io/badge/Figure--Gallery-284%20Offline%20Previews-5A3E85.svg">
  <img alt="500 ICLR Cases" src="https://img.shields.io/badge/Rebuttal--DB-500%20ICLR%20Cases-B5542D.svg">
  <img alt="English and Chinese" src="https://img.shields.io/badge/docs-English%20%7C%20中文-404040.svg">
</p>

English · [简体中文](README.zh-CN.md)

**Academic Research Suite** unifies the entire research-paper lifecycle—from problem value screening and falsification experiments to figure retrieval, camera-ready plotting, `booktabs` tables, systematic surveys, blind review, and evidence-bounded rebuttals—inside **one self-contained, progressive-disclosure Agent Skill** with zero external skill dependencies.

## Five Integrated Pillars

| Pillar | Capabilities Included | Primary References & Executable Tools |
|---|---|---|
| **1. Problem Framing & Experiment Guardrails** | Gate-0 real-demand & anti-residual veto, `Significance` vs. `Soundness` separation, Anti-Defensive-Bonsai ecological coverage audits, `HARD GO / PIVOT / HARD KILL` matrices, three pre-emptive controls, protocol naming separation, leakage & DUA compliance | `scientific-taste-and-anti-goodhart.md`, `dialectical-core.md`, `evidence-and-experiments.md`, `owner-paper-taste.md`, [validate_work_product.py](skills/academic-research-suite/scripts/validate_work_product.py) |
| **2. Top-Venue Prose, Bilingual Revision & Survey Audits** | Concrete physical/behavioral prose over abstract nouns, zero AI-template chains, 7 landmark paper dissections, strict abstract word caps, zero-tolerance banned-terminology checklist, bilingual LaTeX sync without claim/citation drift, empirical ACL Main 7-Gate survey rubric | `top-venue-writing-taste.md`, `exemplar-dissection.md`, `section-playbook.md`, `translation-and-language.md`, `restrained-revision-and-compression.md`, `acl-main-survey-rubric.md` |
| **3. Built-In Figure Gallery, Matplotlib Kit, Tables & UI** | **Two-stage figure workflow**: Stage 1 queries and serves the **embedded pure-stdlib figure gallery** (284 curated previews across 10 plot types, zero external install); Stage 2 renders low-saturation Morandi/jewel palettes, Times/STIX serif, exact print widths, `audit_figure()` collision checks, zero-vline `booktabs` LaTeX tables, `<= 4`-color horizontal-math schematics, and Apple × Linear academic UI tokens | `figure-gallery-workflow.md`, `palettes-and-typography.md`, `chart-archetypes.md`, `latex-tables.md`, `schematic-diagrams.md`, `academic-ui-taste.md`, [figure_gallery.py](skills/academic-research-suite/scripts/figure_gallery.py), [academic_plot_kit.py](skills/academic-research-suite/scripts/academic_plot_kit.py), [latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py) |
| **4. Blind Review, Reviewer/AC Simulation & Rebuttal** | Converging internal review (`FATAL/MAJOR/MINOR/EXPRESSION/EXTERNAL-EVIDENCE`), four-state evidence ledger, numbered (`W1/Q1`) table-driven rebuttals, text-grounded Reviewer + AC dual-perspective judgment simulation, searchable **500-case ICLR 2022/2023 archive**, and strict character-budget compression | `review-and-convergence.md`, `rebuttal-playbook.md`, `iclr-rebuttal-workflow.md`, `reviewer-ac-simulation.md`, `case-lessons.md`, `cases.jsonl`, [search_cases.py](skills/academic-research-suite/scripts/search_cases.py) |
| **5. Optional LaTeX Live Sync** | Live read/patch/figure-upload/inline-comment-reply/compile workflow for self-hosted TexLite servers (credentials stored strictly outside the repository) | `texlite-bridge.md` |

## Publication Visual Showcase (Synthetic Demo Data)

All charts and tables below are generated programmatically via [academic_plot_kit.py](skills/academic-research-suite/scripts/academic_plot_kit.py) and [latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py) with `audit_figure()` passing zero clipping or overlap warnings.

### 1. Multi-Panel CI Sensitivity Curve & Jittered Node Strip

<p align="center">
  <img src="assets/demo_multipanel_sensitivity.png" alt="Multi-panel sensitivity curve with 95% CI bands and jittered target-node strip" width="96%">
</p>

### 2. Paired `y = x` Identity Scatter & Single-Column Log-Param Jump

<table>
  <tr>
    <td width="58%" align="center">
      <img src="assets/demo_paired_identity_scatter.png" alt="Square-panel paired y=x identity scatter across five cohorts" width="100%"><br/>
      <sub><b>Paired <code>y = x</code> Identity Scatter</b> · Disjoint 5-cohort color+shape map, bold <code>(a)/(b)</code> tags</sub>
    </td>
    <td width="42%" align="center">
      <img src="assets/demo_param_performance_jump.png" alt="Single-column log-parameter vs performance paired jump scatter" width="100%"><br/>
      <sub><b>Log-Param Paired Jump</b> · 13 WCAG &ge; 4.5:1 colors, hatched <code>+Ours</code>, negative control ring</sub>
    </td>
  </tr>
</table>

### 3. Diverging Heatmap, 100% Stacked Composition & Spectral Quantiles

<table>
  <tr>
    <td width="48%" align="center">
      <img src="assets/demo_diverging_heatmap.png" alt="Blue-white-crimson diverging heatmap with marginal means" width="100%"><br/>
      <sub><b>Diverging Heatmap</b> · Blue–White–Crimson centered at 0 + marginal <code>Mean</code></sub>
    </td>
    <td width="52%" align="center">
      <img src="assets/demo_stacked_composition.png" alt="100% horizontal stacked composition bars with sample counts" width="100%"><br/>
      <sub><b>100% Stacked Composition</b> · Right-aligned <code>n</code> counts + auto-suppressed micro-labels</sub><br/><br/>
      <img src="assets/demo_spectral_quantile_curve.png" alt="Log-Y spectral power density median and 35-65th percentile ribbons" width="100%"><br/>
      <sub><b>Log-Y Spectral Quantiles</b> · Median curves + 35–65th pct. ribbons + band guides</sub>
    </td>
  </tr>
</table>

### 4. Script-Generated Zero-Vline `booktabs` LaTeX Tables

<p align="center">
  <img src="assets/demo_tables_preview.png" alt="Compiled booktabs LaTeX table showcase: CI mode, green dagger plug-and-play, inline deltas, and checkmark ablation matrix" width="92%">
</p>

## Quick Start & Installation

Works directly with **Codex**, **Claude Code**, **Antigravity**, **Orca**, and any `SKILL.md`-compatible agent. No separate `AgentFigureGallery` installation or environment variables are needed.

**macOS / Linux (1-click install to `~/.agents`, `~/.claude`, `~/.codex`)**

```bash
git clone https://github.com/XingXingYuoos/academic-research-suite.git
bash ./academic-research-suite/install.sh
```

**Windows PowerShell (1-click install)**

```powershell
git clone https://github.com/XingXingYuoos/academic-research-suite.git
powershell -ExecutionPolicy Bypass -File .\academic-research-suite\install.ps1
```

Or copy `skills/academic-research-suite/` manually into any agent `skills/` directory.

## Built-In Executable Toolkit

All core CLI utilities use the **Python 3.10+ standard library** (`matplotlib` and `numpy` are required only when rendering figures via `academic_plot_kit.py`):

```bash
# 1. Verify full skill integrity (links, 284 offline previews, gallery roundtrip, 500 ICLR cases, scripts)
python skills/academic-research-suite/scripts/verify_suite.py

# 2. Query & serve the built-in scientific figure reference gallery (284 curated previews offline)
python skills/academic-research-suite/scripts/figure_gallery.py query --task "multi-panel cross-cohort benchmark"
python skills/academic-research-suite/scripts/figure_gallery.py gallery --plot-type benchmark_performance --limit 30 --serve
python skills/academic-research-suite/scripts/figure_gallery.py prefer --session <session_id> --like B01 --select B01
python skills/academic-research-suite/scripts/figure_gallery.py bundle --session <session_id> --copy-scripts

# 3. Search the bundled 500-case ICLR 2022/2023 rebuttal archive (read-only)
python skills/academic-research-suite/scripts/search_cases.py 公平 --limit 4
python skills/academic-research-suite/scripts/search_cases.py --case C077 --json

# 4. Generate zero-vline booktabs LaTeX tables directly from JSON metrics
python skills/academic-research-suite/scripts/latex_table_builder.py --input metrics.json --kind plug_and_play --mode ci_dagger --output table.tex

# 5. Validate long-form dialectical writing, experiment, or rebuttal artifact packages
python skills/academic-research-suite/scripts/validate_work_product.py research_writing_output --route full --min-review-rounds 2 --strict-v2
```

> If you later download a larger external 16k+ `full-public` figure pack, pass `--kb-root <dir>` (or set `ACADEMIC_SUITE_FIGURE_KB_ROOT`) to `figure_gallery.py` without modifying the skill.

## Repository Map

```text
academic-research-suite/
├── README.md
├── README.zh-CN.md
├── LICENSE
├── THIRD_PARTY_ATTRIBUTION.md
├── install.sh / install.ps1
├── .github/workflows/tests.yml
├── assets/                                  # 7 synthetic visual previews for README showcase
├── skills/academic-research-suite/          # Self-contained drop-in Agent Skill
│   ├── SKILL.md                             # Progressive-disclosure master router
│   ├── README.md
│   ├── agents/openai.yaml
│   ├── figure_gallery/                      # Embedded MIT AgentFigureGallery engine + UI + 284 previews
│   ├── references/                          # 27 domain references + 500-case ICLR archive (cases.jsonl)
│   ├── scripts/                             # 7 executable Python tools + self-verifier
│   └── templates/                           # Standalone booktabs LaTeX template
└── tests/
    └── test_suite.py                        # Structure, link, gallery, ICLR DB, and redaction tests
```

## Validation

```bash
python -m unittest discover -s tests -v
```

## Attribution & License

- Released under the [MIT License](LICENSE).
- Built-in figure gallery engine, web UI, and curated minimal preview pack incorporate upstream MIT-licensed components from [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery); ICLR rebuttal case references index public OpenReview records from [qhjqhj00/iclr-openreview-reviews](https://github.com/qhjqhj00/iclr-openreview-reviews). See [THIRD_PARTY_ATTRIBUTION.md](THIRD_PARTY_ATTRIBUTION.md) for details.
