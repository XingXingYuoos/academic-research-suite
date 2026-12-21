# academic-research-suite

Self-contained top-venue academic research skill unifying Gate-0 problem framing, pre-registered experiments, top-venue prose & survey standards, an embedded pure-stdlib visual figure gallery (284 curated previews across 10 plot types), publication-grade Matplotlib & `booktabs` LaTeX toolkits, converging peer review, 500-case ICLR Reviewer/AC rebuttal simulation, and optional TexLite live sync.

## Quick Verification

```bash
python scripts/verify_suite.py
```

## Key Entrypoints

- **Built-in Figure Gallery (zero external install)**:
  ```bash
  python scripts/figure_gallery.py query --task "<your figure task>"
  python scripts/figure_gallery.py gallery --plot-type benchmark_performance --limit 30 --serve
  ```
- **500-Case ICLR Rebuttal Archive**:
  ```bash
  python scripts/search_cases.py 公平 --limit 4
  ```
- **Work Product Validator**:
  ```bash
  python scripts/validate_work_product.py research_writing_output --route full --min-review-rounds 2 --strict-v2
  ```
