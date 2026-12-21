---
name: academic-research-suite
description: Unified end-to-end top-venue academic research skill integrating Gate-0 dialectical problem framing, pre-registered falsification experiments, owner & landmark writing taste, bilingual LaTeX revision, ACL Main 7-Gate survey auditing, AgentFigureGallery-guided publication figures, zero-vline booktabs LaTeX tables, restrained schematics, academic UI styling, converging peer review, 500-case ICLR Reviewer/AC rebuttal simulation, character-budget compression, and optional TexLite live sync.
scope: both
tags:
  - academic-writing
  - dialectical-research
  - scientific-figures
  - agent-figure-gallery
  - latex-tables
  - survey-rubric
  - peer-review
  - rebuttal
---

# Academic Research Suite

Unified personal skill for top-tier CS, AI, biomedical engineering, and neuroscience venues (ACL Main, NeurIPS, ICML, ICLR, AAAI, IEEE Transactions, Nature Portfolio). Operates via **progressive disclosure**: read only the route-matched references and scripts needed for the current task rather than loading every manual into context.

## Integrated Architecture (10 Source Skills Unified)

1. **Problem Framing, Dialectical Inquiry & Experiment Guardrails**: integrates `dialectical-paper-writing` (v2.0) and `owner-paper-taste` (framing, diagnostic-to-intervention verification, structural negative controls, and post-review protocol guardrails).
2. **Publication Prose, Bilingual Revision & Survey Rubric**: integrates `top-venue-writing-taste` (v2 + 7 landmark papers), `owner-paper-taste` (prose/math style), `restrained-academic-revision`, and `acl-main-survey-rubric` (empirical 7-Gate survey rubric + global zero-tolerance academic terminology standard).
3. **Gallery-Guided Figures, Booktabs Tables, Schematics & Academic UI**: embeds **`AgentFigureGallery`** (built-in pure-stdlib retrieval engine, local web gallery UI, and 284 curated previews across 10 plot types—zero external install required) fused with **`academic-visual-craft`** (low-saturation Morandi/jewel palettes, Times/STIX serif, `academic_plot_kit.py`, automated `audit_figure()`, `latex_table_builder.py`, schematics, and Apple x Linear academic UI tokens).
4. **Peer Review, Reviewer/AC Simulation & Evidence-Bounded Rebuttal**: integrates `iclr-rebuttal` (Reviewer/AC dual simulation + searchable 500-case ICLR 2022/2023 reference DB), `dialectical-paper-writing` (review convergence + rebuttal playbook), and `rebuttal-precision-discipline` (strict character-budget compression).
5. **LaTeX Live Delivery (Optional Bridge)**: integrates `texlite-bridge` for live browser sync, figure upload, inline comment replies, and remote TeX Live compilation against a self-hosted TexLite server (credentials strictly external).

---

## Always-On Non-Negotiable Guardrails

1. **Gate 0 First (Real-Demand & Anti-Residual Veto)**: Verify real-world demand and community core significance before polishing methodology or prose. Never mask a thin historical incremental residual with technical complexity; if Gate 0 fails, stop polishing, flag `PIVOT / KILL`, and propose problem-level re-anchoring options.
2. **Separate `Significance` from `Soundness` & Enforce Anti-Defensive-Bonsai**: AI is a reliable `Soundness Checker`, not a `Significance` compass. Every new sample filter or restriction must report ecological coverage cost (removed count and retained `%`). Never prune a real phenomenon into a sterile edge case; escalate scope-versus-rigor tradeoffs to the human author.
3. **Zero Fabrication, Explicit Provenance & Four-State Evidence Discipline**:
   - Never invent numbers, p-values, citations, splits, implementation details, venue limits, or hidden reviewer motives.
   - Track research propositions by provenance (`R` reference, `U` user, `S` synthesis, `A` AI proposal) and status (`recorded`, `externally verified`, `inferred`, `untested`).
   - In rebuttals, enforce strict factual status (`verified in materials`, `needs author confirmation`, `no current evidence`, `planned / uncompleted`); never write `We have added/revised` for uncompleted work.
   - Separate training-time vs. inference-time information access with distinct protocol names (e.g., `Method-Env` vs. `Method-Cal`); never merge distinct regimes under one ambiguous name.
4. **Top-Venue Academic Terminology Standard (Zero Banned Jargon)**:
   - Maintain publication-grade, restrained academic wording in both papers and technical discussions.
   - Zero tolerance for promotional hype (`groundbreaking`, `dramatically`, `SOTA`, `seamless`), exclamation marks, decorative emojis, AI-template sentence chains, and colloquial/report jargon (full checklist in [top-venue-writing-taste.md](references/top-venue-writing-taste.md)).
   - Use `prove` only for mathematical proofs and `significantly` only with a reported statistical test.
5. **Privacy, DUA & Execution Hygiene**:
   - Never send DUA-restricted clinical/private data (e.g., MIMIC) to non-ZDR external APIs; never print credentials or tokens.
   - Use the built-in self-contained `scripts/figure_gallery.py` (`figure_gallery/`, 284 offline previews) by default; pass `--kb-root` only if upgrading to an external 16k+ pack.
   - On low-RAM workstations, offload heavy plotting, batch scanning, and LaTeX builds to a remote compute server when available.

---

## Route the Request (Progressive Disclosure Matrix)

Select the smallest route that resolves the real task. Load only the references and scripts listed for the active route.

| Route | Trigger / Task | Load References | Executable Tools |
|---|---|---|---|
| `diagnose` | Value check, direction screening, argument logic map | [scientific-taste-and-anti-goodhart.md](references/scientific-taste-and-anti-goodhart.md), [dialectical-core.md](references/dialectical-core.md), [owner-paper-taste.md](references/owner-paper-taste.md) | — |
| `idea-fusion` | Integrate reference logic with author ideas | [dialectical-core.md](references/dialectical-core.md), [scientific-taste-and-anti-goodhart.md](references/scientific-taste-and-anti-goodhart.md) | — |
| `method-design` | Design or simplify method/module architecture | [dialectical-core.md](references/dialectical-core.md), [owner-paper-taste.md](references/owner-paper-taste.md) | — |
| `experiment-design` | Pre-registered falsification matrix, fair controls, leakage/DUA audit | [evidence-and-experiments.md](references/evidence-and-experiments.md), [owner-paper-taste.md](references/owner-paper-taste.md), [artifact-templates.md](references/artifact-templates.md) | [validate_work_product.py](scripts/validate_work_product.py) |
| `section-rewrite` | Rewrite Abstract, Intro, Related Work, Methods, Results, or Conclusion | [section-playbook.md](references/section-playbook.md), [top-venue-writing-taste.md](references/top-venue-writing-taste.md), [owner-paper-taste.md](references/owner-paper-taste.md), [exemplar-dissection.md](references/exemplar-dissection.md) | — |
| `bilingual-sync` | Chinese-to-English translation or paragraph-level LaTeX sync | [translation-and-language.md](references/translation-and-language.md), [restrained-revision-and-compression.md](references/restrained-revision-and-compression.md), [top-venue-writing-taste.md](references/top-venue-writing-taste.md) | — |
| `full-paper` | End-to-end structural paper reconstruction & multi-round audit | All `core` & `writing` references above + [review-and-convergence.md](references/review-and-convergence.md) | [validate_work_product.py](scripts/validate_work_product.py) |
| `survey` | ACL Main / top-venue systematic survey outline, draft, or audit | [acl-main-survey-rubric.md](references/acl-main-survey-rubric.md), [top-venue-writing-taste.md](references/top-venue-writing-taste.md), [section-playbook.md](references/section-playbook.md) | — |
| `figure` | Create or redesign any scientific figure / multi-panel chart | [figure-gallery-workflow.md](references/figure-gallery-workflow.md), [palettes-and-typography.md](references/palettes-and-typography.md), [chart-archetypes.md](references/chart-archetypes.md), [owner-paper-taste.md](references/owner-paper-taste.md) | [figure_gallery.py](scripts/figure_gallery.py), [academic_plot_kit.py](scripts/academic_plot_kit.py) |
| `schematic` | Page-1 motivation teaser (Fig 1) or method swimlane (Fig 2) | [schematic-diagrams.md](references/schematic-diagrams.md), [palettes-and-typography.md](references/palettes-and-typography.md), [owner-paper-taste.md](references/owner-paper-taste.md) | [academic_plot_kit.py](scripts/academic_plot_kit.py) |
| `table` | Main benchmark, plug-and-play paired, or `✓/✗` ablation LaTeX tables | [latex-tables.md](references/latex-tables.md) | [latex_table_builder.py](scripts/latex_table_builder.py), [latex_tables_template.tex](templates/latex_tables_template.tex) |
| `academic-ui` | Paper revision studio, evaluation dashboard, or HTML review preview | [academic-ui-taste.md](references/academic-ui-taste.md) | CSS tokens in [academic-ui-taste.md](references/academic-ui-taste.md) |
| `review` | Independent blind peer review or multi-round internal convergence | [review-and-convergence.md](references/review-and-convergence.md), [scientific-taste-and-anti-goodhart.md](references/scientific-taste-and-anti-goodhart.md) | [validate_work_product.py](scripts/validate_work_product.py) |
| `rebuttal` | Live peer-review rebuttal, Reviewer/AC simulation, 500-case lookup, or character-budget compression | [rebuttal-playbook.md](references/rebuttal-playbook.md), [iclr-rebuttal-workflow.md](references/iclr-rebuttal-workflow.md), [reviewer-ac-simulation.md](references/reviewer-ac-simulation.md), [restrained-revision-and-compression.md](references/restrained-revision-and-compression.md), [case-lessons.md](references/case-lessons.md) | [search_cases.py](scripts/search_cases.py), [validate_work_product.py](scripts/validate_work_product.py) |
| `latex-sync` | Live read/patch/upload figures/reply comments/compile on TexLite | [texlite-bridge.md](references/texlite-bridge.md) | External `texlite_ai.py` / `texlite-ai` |

---

## Core Operational Workflows

### A. Dialectical Research & Experiment Flow (`diagnose` / `method-design` / `experiment-design`)

Follow the controlling sequence:
`Gate 0 (real demand & community core question)` -> `concrete object, analysis level & ecological prevalence` -> `dominant expectation` -> `contradictory observation / strongest competing explanation` -> `candidate mechanism` -> `boundary conditions` -> `discriminating falsification test` -> `bounded synthesis`.

- Before scaling compute, lock a **Hypothesis–Experiment–Decision Matrix** (`HARD GO / PIVOT / HARD KILL`), a **data-funnel coverage audit**, and three pre-emptive controls embedded in the first submission: (1) random/null baseline or zero-intervention control, (2) structural negative control ($\Delta \approx 0$ on architectures not consuming the mechanism), and (3) clean-input selectivity / strict subject-independent split verification.
- Run raw-sample and parser audits immediately after core runs; treat code–paper disagreement as a scientific blocker.

### B. Two-Stage Scientific Figure Flow (`figure` / `schematic` / `table`)

Every figure creation or revision follows the fused two-stage pipeline in [figure-gallery-workflow.md](references/figure-gallery-workflow.md):

1. **Stage 1 — Visual Reference Retrieval (Built-In `figure_gallery.py`)**:
   - Query task-matched plot types: `python scripts/figure_gallery.py query --task "<task>"`.
   - Generate candidate gallery for human selection (all 284 previews bundled offline): `python scripts/figure_gallery.py gallery --plot-type <plot_type> --task "<task>" --limit 30 --serve`.
   - Persist human feedback (`like`, `reject`, `select`, `global_like`, `global_reject`): `python scripts/figure_gallery.py prefer --session <session_id> --like <ID> --reject <ID> --select <ID>`.
   - Export selected reference bundle: `python scripts/figure_gallery.py bundle --session <session_id> --copy-scripts`.
2. **Stage 2 — Restrained Implementation & Automated Audit (`Academic Visual Craft`)**:
   - Adopt structural composition from the bundle while enforcing `apply_academic_style()` in [academic_plot_kit.py](scripts/academic_plot_kit.py): `#FFFFFF` canvas, low-saturation Morandi/jewel palette (`WCAG >= 4.5:1`), regular-weight Times/STIX serif (bold strictly for panel tags `(a)–(d)` or highlights), exact print column widths (`3.3125 in` single-col / `7.00–7.16 in` double-col), top-centered frameless shared legends, unique `(color, marker)` semantics, and TrueType Type 42 font embedding.
   - Never hand-transcribe numbers: read directly from saved JSON/CSV/NPZ artifacts (build zero-vline `booktabs` tables via [latex_table_builder.py](scripts/latex_table_builder.py)).
   - Run `audit_figure(fig)` and fix every reported clipping, overlap, aspect-ratio, or contrast issue before exporting dual `PDF` + `600 DPI PNG` via `save_publication_figure()` and visually inspecting the rendered preview.
   - For schematics (`Fig 1` / `Fig 2`): `<= 4` core semantic colors, horizontal-only math, explicit `Path A vs. Path B` protocol fork boxes, and self-contained captions.

### C. Publication Prose & Survey Flow (`section-rewrite` / `bilingual-sync` / `survey`)

- Lead with direct findings and concrete physical/behavioral mechanisms (`core finding -> direct evidence -> bounded interpretation -> necessary boundary`).
- Respect strict abstract caps (`<= 150` words for Nature Portfolio; `<= 180` words for ACL/NeurIPS/ICML/ICLR) with only 2–3 decisive contrast numbers; evict engineering defenses to Methods; expand every acronym on first use.
- For Chinese-to-English or LaTeX paragraph sync, preserve logical relations, scope qualifiers, `\cite{}`/`\ref{}` keys, and mathematical notation verbatim.
- For pure surveys (`survey`), pass all **7 ACL Main Gates** in [acl-main-survey-rubric.md](references/acl-main-survey-rubric.md) and attach the mandatory 7-Gate self-audit receipt line.

### D. Unified Review & Evidence-Bounded Rebuttal Flow (`review` / `rebuttal`)

- **Internal Review (`review`)**: Audit the latest manuscript fresh, separating `Significance` from `Soundness`, classifying every finding as `FATAL`, `MAJOR`, `MINOR`, `EXPRESSION`, or `EXTERNAL-EVIDENCE`, and applying the Anti-Defensive-Bonsai and Critique-Inflation brakes.
- **Live Rebuttal (`rebuttal`)**:
  1. Verify target-year venue rules (word/character limit, counting units, revision policy, anonymity, AI disclosure; never rely on [rules-2027-snapshot.md](references/rules-2027-snapshot.md) as live verification—mark unverified limits as `待在 OpenReview/投稿界面确认`).
  2. Build a stable numbered issue ledger (`R1.W1 / R1.Q1`) with explicit four-state evidence tags.
  3. Optionally query the bundled 500-case ICLR 2022/2023 archive (respecting [case-lessons.md](references/case-lessons.md) and [case-audit.json](references/case-audit.json) scope boundaries—never treat stratified archive counts as strategy success probabilities or borrow archive facts for the user's paper):
     ```bash
     python scripts/search_cases.py <keywords> --limit 4
     python scripts/search_cases.py --case C077 --json
     ```
  4. When asked for reviewer profiling, score-change assessment, or Reviewer/AC simulation, follow [reviewer-ac-simulation.md](references/reviewer-ac-simulation.md) (present overall judgment first, then each reviewer's `reaction -> point-by-point notes`, then AC `overall judgment -> decision points`; never promise score increases or fabricate hidden motives).
  5. Draft concise, numbered, table-driven, non-defensive English responses plus faithful Chinese alignment; compress to exact character limits without deleting statistical bounds or upgrading planned work to completed revisions.

---

## Bundled Executable Toolkit

Run all commands from this skill's root directory (or by explicit script path):

```bash
# 1. Verify full mega-skill integrity (links, frontmatter, scripts, embedded 284-preview gallery, zero-secret/jargon checks)
python scripts/verify_suite.py

# 2. Validate structured research/paper/experiment/rebuttal artifact packages
python scripts/validate_work_product.py research_writing_output --route full --min-review-rounds 2 --strict-v2

# 3. Search 500-case ICLR 2022/2023 rebuttal archive (read-only, stdlib only)
python scripts/search_cases.py 公平 --limit 4

# 4. Query and serve built-in visual scientific figure references (zero external install)
python scripts/figure_gallery.py query --task "<user figure task>"
python scripts/figure_gallery.py gallery --plot-type <plot_type> --task "<user figure task>" --limit 30 --serve

# 5. Generate publication-grade figures / booktabs LaTeX tables
# Import scripts/academic_plot_kit.py (apply_academic_style, audit_figure, save_publication_figure)
# Import scripts/latex_table_builder.py (build_main_benchmark_table, build_plug_and_play_table, build_ablation_matrix_table)
```

---

## Unified Completion Gates

Before finishing any deliverable, confirm every applicable gate passes:

- [ ] **Value & Scope**: Gate 0 cleared; `Significance` and `Soundness` separated; ecological coverage preserved; protocol regimes distinctly named.
- [ ] **Evidence & Integrity**: Zero fabricated numbers/citations; `R/U/S/A` provenance and four-state rebuttal evidence boundaries respected; code, tables, figures, and prose numerically aligned; DUA/privacy compliant.
- [ ] **Prose & Terminology**: Passes the six-point surgical display-first audit, target abstract word cap, acronym expansion, and zero-tolerance banned-terminology check (plus 7-Gate receipt for surveys).
- [ ] **Visuals & Tables**: Built-in `scripts/figure_gallery.py` consulted when creating/redesigning figures; low-saturation palette (`WCAG >= 4.5:1`), Times/STIX serif, `audit_figure()` zero warnings, vector PDF + 600 DPI PNG visually inspected; zero-vline script-generated `booktabs` tables; schematics `<= 4` colors with horizontal math.
- [ ] **Rebuttal Readiness**: Venue rules verified or explicitly flagged pending portal check; planned vs. completed revisions separated; character count verified with statistical caveats intact; unconfirmed placeholders flagged before calling any draft submission-ready.
