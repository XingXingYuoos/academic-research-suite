# Third-Party Attribution

`academic-research-suite` incorporates and integrates the following open-source components and public metadata archives under their respective license terms:

1. **AgentFigureGallery** (`skills/academic-research-suite/figure_gallery/`)
   - Upstream repository: <https://github.com/Dsadd4/AgentFigureGallery>
   - License: MIT License (full license text preserved at `skills/academic-research-suite/figure_gallery/LICENSE` and upstream attribution notice at `skills/academic-research-suite/figure_gallery/THIRD_PARTY_ATTRIBUTION.md`).
   - Scope included: pure Python standard-library CLI/server engine, reference gallery web UI, and the curated private-filtered 284-candidate minimal public preview pack (`assets/packs/minimal/previews/`). Candidate metadata preserves upstream repository provenance (`source_repo`, `script_path_rel`, `reference_candidate_id`).

2. **ICLR 2022/2023 OpenReview Rebuttal Archive Index** (`skills/academic-research-suite/references/cases.jsonl`)
   - Upstream public archive: <https://github.com/qhjqhj00/iclr-openreview-reviews>
   - Provenance and audit bounds documented in `skills/academic-research-suite/references/source-manifest.json`, `case-audit.json`, and `case-lessons.md`.
   - Scope included: 500 structured analytical focal annotations (250 from ICLR 2022, 250 from ICLR 2023) referencing public OpenReview forum URLs for evidence-bounded rebuttal analysis.

3. **Author Open-Source Academic Skills**
   - Unifies components from `XingXingYuoos/dialectical-paper-writing`, `XingXingYuoos/academic-visual-craft`, and `XingXingYuoos/paper-workbench` (MIT License).
