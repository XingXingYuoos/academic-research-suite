<p align="center">
  <img src="assets/plates/hero_banner_en.png" alt="Academic Research Suite — Self-contained progressive-disclosure Agent Skill architecture" width="100%">
</p>

<p align="center">
  <a href="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml"><img alt="CI Tests" src="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-006450.svg?style=flat"></a>
  <img alt="284 Offline Figure Previews" src="https://img.shields.io/badge/Figure%20Gallery-284%20Offline%20Previews-0D7DBA.svg?style=flat">
  <img alt="500 ICLR Cases" src="https://img.shields.io/badge/ICLR%20Archive-500%20Indexed%20Cases-B5542D.svg?style=flat">
  <img alt="Zero External Skill Install" src="https://img.shields.io/badge/Dependencies-Pure%20Python%20Stdlib-475569.svg?style=flat">
</p>

<p align="center">
  <strong>English</strong> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a> &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <a href="#five-modules--visual-workflows">Module Workflows</a> &nbsp;·&nbsp;
  <a href="#publication-visual-showcase">Visual Showcase</a> &nbsp;·&nbsp;
  <a href="#built-in-cli-toolkit">CLI Toolkit</a>
</p>

---

**Academic Research Suite** consolidates the entire top-venue scientific workflow—value-first problem screening, pre-registered falsification experiments, surgical prose, ACL Main 7-Gate survey auditing, an embedded 284-preview figure gallery, publication-grade Matplotlib & `booktabs` LaTeX builders, and 500-case ICLR Reviewer/AC rebuttal simulation—into **one self-contained, progressive-disclosure Agent Skill**.

## Quick Start

Compatible out of the box with **Codex CLI**, **Claude Code**, **Antigravity**, **Orca**, and **Paper Workbench**. No external `AgentFigureGallery` installation or environment variable configuration is required.

<table>
<tr>
<td width="50%" valign="top">

**macOS / Linux (1-Click Install)**

```bash
git clone https://github.com/XingXingYuoos/academic-research-suite.git
bash ./academic-research-suite/install.sh
```

</td>
<td width="50%" valign="top">

**Windows PowerShell (1-Click Install)**

```powershell
git clone https://github.com/XingXingYuoos/academic-research-suite.git
powershell -ExecutionPolicy Bypass -File .\academic-research-suite\install.ps1
```

</td>
</tr>
</table>

> Or drop `skills/academic-research-suite/` directly into any agent's `skills/` directory, then invoke with **`$academic-research-suite`** (or describe your research task directly).

---

## Five Modules — Visual Workflows

Every module loads on demand through the `SKILL.md` master router so active sessions stay lean, disciplined, and free of unrelated boilerplate.

### Module 01 · Problem Framing & Pre-Registered Experiment Guardrails

<p align="center">
  <img src="assets/plates/module_01_framing_en.png" alt="Module 01 workflow: Gate-0 value veto, dialectical kernel, pre-registered falsification matrix, three pre-emptive controls, and anti-defensive-bonsai coverage audit" width="100%">
</p>

- **Gate-0 Value Veto**: Screens real-world demand and community core significance before polishing methods; halts complexity masking with an explicit `PIVOT / KILL` decision when a premise is only a thin historical residual.
- **Pre-Registered Falsification**: Locks `HARD GO / PIVOT / HARD KILL` thresholds, fail-fast cheap probes, and three pre-emptive controls (confounder decoupling, structural negative control $\Delta \approx 0$, and clean selectivity) into Draft 1.
- **Anti-Defensive-Bonsai & Protocol Integrity**: Audits retained population `%` for every filter, separates `Significance` from `Soundness`, enforces distinct protocol names across training vs. inference (`Method-Env` vs. `Method-Cal`), and blocks DUA-restricted data from non-ZDR external APIs.

---

### Module 02 · Surgical Publication Prose, Bilingual Sync & ACL Main 7-Gate Survey

<p align="center">
  <img src="assets/plates/module_02_writing_en.png" alt="Module 02 workflow: Dual-track surgical empirical prose, bilingual LaTeX sync, and empirical ACL Main 7-Gate survey audit" width="100%">
</p>

- **Concrete Physics over Abstract Nouns**: Grounded in 7 landmark papers (He 2016, Zhang 2017, Recht 2019, McCoy 2019, Ilyas 2019, Geirhos 2019/2020, DeGrave 2021)—eliminates AI template sentence chains, promotional adjectives, and engineering defense inside abstracts.
- **Zero-Drift Bilingual LaTeX Revision**: Synchronizes Chinese and English paragraphs while preserving logical negation, statistical bounds, scope qualifiers, and every `\cite{}` / `\ref{}` macro verbatim.
- **Empirical ACL Main 7-Gate Survey Rubric (`survey`)**: Enforces computational-linguistics subject alignment (`G1`), orthogonal taxonomy consistency (`G2`), symmetric critical neutrality (`G3`), actionable evaluation protocols (`G4`), 8-page layering with quantitative anchors (`G5`), three-layer conclusions (`G6`), and zero-tolerance terminology discipline (`G7`).

---

### Module 03 · Built-In Figure Gallery, Matplotlib Kit, Booktabs Tables & Schematics

<p align="center">
  <img src="assets/plates/module_03_visuals_en.png" alt="Module 03 workflow: Two-stage figure pipeline from embedded 284-preview figure gallery to Morandi/Times Matplotlib rendering, automated audit_figure collision checks, and zero-vline booktabs LaTeX tables" width="100%">
</p>

- **Stage 1 — Built-In Visual Reference Gallery (`scripts/figure_gallery.py`)**: Pure Python standard-library retrieval engine, web UI, and **284 offline curated previews** across 10 plot types—query, review candidates visually, record `like / reject / select / global_reject` preferences, and export reference bundles with zero external install.
- **Stage 2 — Restrained Publication Rendering (`scripts/academic_plot_kit.py`)**: Translates structural inspiration into low-saturation Morandi/jewel palettes (`WCAG >= 4.5:1`), Times/STIX serif typography, exact venue column widths (`3.3125 in` / `7.00–7.16 in`), top-centered frameless legends, and automated `audit_figure()` collision verification before exporting vector `PDF` (Type 42) + `600 DPI PNG`.
- **Script-Generated Tables & Schematics**: Builds zero-vline `booktabs` LaTeX tables directly from JSON/CSV evaluation files via [latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py) (zero hand transcription) and bounds architecture schematics to `<= 4` semantic colors with strictly horizontal equations and explicit branch fork boxes.

---

### Module 04 · Converging Peer Review, Reviewer/AC Simulation & 500-Case Rebuttal

<p align="center">
  <img src="assets/plates/module_04_rebuttal_en.png" alt="Module 04 workflow: Dual-lane converging internal blind review and live 500-case ICLR evidence-bounded rebuttal with Reviewer and AC simulation" width="100%">
</p>

- **Converging Blind Review (`review`)**: Evaluates `Significance` and `Soundness` independently, triages issues across `FATAL / MAJOR / MINOR / EXPR / EXT`, halts after two clean passes, and prevents critique inflation from pruning core value.
- **500-Case ICLR Archive & Dual Simulation (`rebuttal`)**: Verifies target-year venue limits, queries the bundled 500-case ICLR 2022/2023 archive via [search_cases.py](skills/academic-research-suite/scripts/search_cases.py), and simulates text-grounded Reviewer and Area Chair judgment shifts without fabricating motives or promising score gains.
- **Four-State Evidence Ledger & Budget Compression**: Strictly separates verified facts, author-confirmation placeholders, missing evidence, and planned work—compressing `W1/Q1` table-driven responses to strict character limits without dropping confidence intervals or scope boundaries.

---

### Module 05 · Self-Contained Cross-Agent Distribution & Optional TexLite Sync

<p align="center">
  <img src="assets/plates/module_05_delivery_en.png" alt="Module 05 workflow: Single-package installation across Codex, Claude Code, Antigravity, Orca, and Paper Workbench plus optional TexLite live LaTeX bridge" width="100%">
</p>

- **One Portable Folder**: Bundles `SKILL.md`, 27 playbooks, 7 stdlib scripts, 284 offline previews, and 500 ICLR cases into one self-verifying unit (`scripts/verify_suite.py`) that installs cleanly across Codex, Claude Code, Antigravity, Orca, and Paper Workbench.
- **Optional TexLite Live Bridge (`latex-sync`)**: Supports atomic LaTeX writes/patches, vector figure upload, Yjs WebSocket live browser sync, multi-core `latexmk` compilation, and inline comment replies with credentials strictly isolated outside the repository.

---

## Publication Visual Showcase

All figures and LaTeX tables below are generated programmatically from synthetic demo data using [academic_plot_kit.py](skills/academic-research-suite/scripts/academic_plot_kit.py) and [latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py), passing `audit_figure()` with zero clipping or overlap warnings.

<p align="center">
  <img src="assets/demo_multipanel_sensitivity.png" alt="Multi-panel 95% CI sensitivity curve and jittered target-node strip" width="96%">
</p>

<table>
  <tr>
    <td width="57%" align="center">
      <img src="assets/demo_paired_identity_scatter.png" alt="Square-panel paired y=x identity scatter across five cohorts" width="100%"><br/>
      <sub><b>Paired <code>y = x</code> Identity Scatter</b> · Disjoint 5-cohort color+shape map, bold <code>(a)/(b)</code> tags</sub>
    </td>
    <td width="43%" align="center">
      <img src="assets/demo_param_performance_jump.png" alt="Single-column log-parameter vs performance paired jump scatter" width="100%"><br/>
      <sub><b>Log-Param Paired Jump</b> · 13 WCAG &ge; 4.5:1 colors, hatched <code>+Ours</code>, negative control ring</sub>
    </td>
  </tr>
  <tr>
    <td width="57%" align="center">
      <img src="assets/demo_diverging_heatmap.png" alt="Blue-white-crimson diverging heatmap with marginal means" width="100%"><br/>
      <sub><b>Diverging Heatmap</b> · Blue–White–Crimson centered at 0 + marginal <code>Mean</code></sub>
    </td>
    <td width="43%" align="center">
      <img src="assets/demo_stacked_composition.png" alt="100% horizontal stacked composition bars with sample counts" width="100%"><br/>
      <sub><b>100% Stacked Composition</b> · Right-aligned <code>n</code> + auto-suppressed micro-labels</sub><br/><br/>
      <img src="assets/demo_spectral_quantile_curve.png" alt="Log-Y spectral power density median and 35-65th percentile ribbons" width="100%"><br/>
      <sub><b>Log-Y Spectral Quantiles</b> · Median curves + 35–65th pct. ribbons</sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="assets/demo_tables_preview.png" alt="Script-generated zero-vline booktabs LaTeX table showcase" width="92%">
</p>

---

## Built-In CLI Toolkit

All core CLI commands run on the **Python 3.10+ standard library** (`matplotlib` and `numpy` are needed only when rendering Matplotlib charts):

```bash
# 1. Verify full self-contained suite (links, 284 offline previews, gallery roundtrip, 500 ICLR cases, scripts)
python skills/academic-research-suite/scripts/verify_suite.py

# 2. Query & serve the built-in figure reference gallery (284 curated previews offline)
python skills/academic-research-suite/scripts/figure_gallery.py query --task "multi-panel cross-cohort benchmark"
python skills/academic-research-suite/scripts/figure_gallery.py gallery --plot-type benchmark_performance --limit 30 --serve
python skills/academic-research-suite/scripts/figure_gallery.py prefer --session <session_id> --like B01 --select B01
python skills/academic-research-suite/scripts/figure_gallery.py bundle --session <session_id> --copy-scripts

# 3. Search the bundled 500-case ICLR 2022/2023 rebuttal archive (read-only)
python skills/academic-research-suite/scripts/search_cases.py 公平 --limit 4
python skills/academic-research-suite/scripts/search_cases.py --case C077 --json

# 4. Generate zero-vline booktabs LaTeX tables directly from JSON evaluation metrics
python skills/academic-research-suite/scripts/latex_table_builder.py --input metrics.json --kind plug_and_play --mode ci_dagger --output table.tex

# 5. Validate structured dialectical writing, experiment, or rebuttal work packages
python skills/academic-research-suite/scripts/validate_work_product.py research_writing_output --route full --min-review-rounds 2 --strict-v2
```

> To point `figure_gallery.py` at an optional external 16k+ `full-public` figure pack later, pass `--kb-root <dir>` or set `ACADEMIC_SUITE_FIGURE_KB_ROOT` without altering the skill.

<details>
<summary><strong>Expand Complete 15-Route Progressive-Disclosure Matrix &amp; Repository Map</strong></summary>

### Progressive-Disclosure Routes (`SKILL.md`)

| Route | Trigger | Primary References & Tools |
|---|---|---|
| `diagnose` / `idea-fusion` | Gate-0 value check, direction screening, premise fusion | `scientific-taste-and-anti-goodhart.md`, `dialectical-core.md`, `owner-paper-taste.md` |
| `method-design` / `experiment-design` | Architecture rationale, `HARD GO/PIVOT/KILL` matrix, 3 controls | `evidence-and-experiments.md`, `artifact-templates.md`, `validate_work_product.py` |
| `section-rewrite` / `bilingual-sync` / `full-paper` | Surgical drafting, paragraph LaTeX sync, multi-round rebuild | `section-playbook.md`, `top-venue-writing-taste.md`, `exemplar-dissection.md`, `translation-and-language.md`, `restrained-revision-and-compression.md` |
| `survey` | ACL Main / top-venue systematic survey outline or audit | `acl-main-survey-rubric.md`, `top-venue-writing-taste.md` |
| `figure` / `schematic` / `table` / `academic-ui` | 2-stage figure retrieval & rendering, schematics, `booktabs` tables, UI | `figure-gallery-workflow.md`, `palettes-and-typography.md`, `chart-archetypes.md`, `latex-tables.md`, `schematic-diagrams.md`, `academic-ui-taste.md`, `figure_gallery.py`, `academic_plot_kit.py`, `latex_table_builder.py` |
| `review` / `rebuttal` | Converging blind review, Reviewer/AC sim, 500-case lookup, compression | `review-and-convergence.md`, `rebuttal-playbook.md`, `iclr-rebuttal-workflow.md`, `reviewer-ac-simulation.md`, `case-lessons.md`, `cases.jsonl`, `search_cases.py` |
| `latex-sync` | Optional live LaTeX sync & compile against self-hosted TexLite | `texlite-bridge.md` |

### Repository Map

```text
academic-research-suite/
├── README.md / README.zh-CN.md
├── LICENSE / THIRD_PARTY_ATTRIBUTION.md
├── install.sh / install.ps1
├── .github/workflows/tests.yml
├── assets/
│   ├── plates/                              # 12 Retina (2x) EN/ZH schematic & workflow plates
│   └── demo_*.png                           # 7 synthetic publication visual previews
├── skills/academic-research-suite/          # Self-contained drop-in Agent Skill
│   ├── SKILL.md                             # Progressive-disclosure master router
│   ├── agents/openai.yaml
│   ├── figure_gallery/                      # Embedded MIT AgentFigureGallery engine + UI + 284 previews
│   ├── references/                          # 27 domain references + 500-case ICLR archive (cases.jsonl)
│   ├── scripts/                             # 7 executable Python tools + verify_suite.py
│   └── templates/                           # Standalone booktabs LaTeX template
└── tests/
    └── test_suite.py                        # Structure, link, parity, gallery, ICLR DB & redaction tests
```

</details>

---

## Validation, Attribution & License

Run the full cross-platform test and redaction hygiene suite locally:

```bash
python -m unittest discover -s tests -v
```

- Released under the [MIT License](LICENSE).
- Built-in figure gallery components incorporate MIT-licensed upstream work from [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery); ICLR rebuttal case references index public OpenReview records from [qhjqhj00/iclr-openreview-reviews](https://github.com/qhjqhj00/iclr-openreview-reviews). Full details in [THIRD_PARTY_ATTRIBUTION.md](THIRD_PARTY_ATTRIBUTION.md).
