from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "academic-research-suite"
SCRIPTS_DIR = SKILL_DIR / "scripts"
ASSETS_DIR = ROOT / "assets"


class AcademicResearchSuiteTests(unittest.TestCase):
    def test_required_top_level_and_skill_files_exist(self) -> None:
        required = (
            ROOT / "README.md",
            ROOT / "README.zh-CN.md",
            ROOT / "LICENSE",
            ROOT / "THIRD_PARTY_ATTRIBUTION.md",
            ROOT / ".gitignore",
            ROOT / "install.ps1",
            ROOT / "install.sh",
            SKILL_DIR / "SKILL.md",
            SKILL_DIR / "agents" / "openai.yaml",
            SKILL_DIR / "figure_gallery" / "LICENSE",
            SKILL_DIR / "figure_gallery" / "data" / "reference_candidate_index.json",
            SKILL_DIR / "figure_gallery" / "frontend" / "reference_gallery" / "index.html",
            SCRIPTS_DIR / "figure_gallery.py",
            SCRIPTS_DIR / "academic_plot_kit.py",
            SCRIPTS_DIR / "latex_table_builder.py",
            SCRIPTS_DIR / "validate_work_product.py",
            SCRIPTS_DIR / "search_cases.py",
            SCRIPTS_DIR / "verify_suite.py",
            SKILL_DIR / "templates" / "latex_tables_template.tex",
        )
        for path in required:
            self.assertTrue(path.is_file(), f"Missing required file: {path}")

    def test_demo_assets_exist(self) -> None:
        expected_pngs = (
            "demo_multipanel_sensitivity.png",
            "demo_paired_identity_scatter.png",
            "demo_param_performance_jump.png",
            "demo_diverging_heatmap.png",
            "demo_stacked_composition.png",
            "demo_spectral_quantile_curve.png",
            "demo_tables_preview.png",
        )
        for name in expected_pngs:
            p = ASSETS_DIR / name
            self.assertTrue(p.is_file(), f"Missing asset: {name}")
            self.assertGreater(p.stat().st_size, 5_000)

        plate_stems = (
            "hero_banner",
            "module_01_framing",
            "module_02_writing",
            "module_03_visuals",
            "module_04_rebuttal",
            "module_05_delivery",
        )
        for stem in plate_stems:
            for lang in ("en", "zh"):
                p = ASSETS_DIR / "plates" / f"{stem}_{lang}.png"
                self.assertTrue(p.is_file(), f"Missing Retina plate: {p.name}")
                self.assertGreater(p.stat().st_size, 50_000)

    def test_bilingual_readme_parity(self) -> None:
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        self.assertIn("README.zh-CN.md", en)
        self.assertIn("README.md", zh)

        def counts(text: str) -> tuple[int, int, int, int]:
            headings = len(re.findall(r"(?m)^#{2,3} ", text))
            fences = len(re.findall(r"(?m)^```", text))
            demos = len(re.findall(r"assets/demo_[a-z_]+\.png", text))
            plates = len(re.findall(r"assets/plates/[a-z0-9_]+\.png", text))
            return headings, fences, demos, plates

        self.assertEqual(counts(en), counts(zh))
        self.assertEqual(counts(en)[2], 7)
        self.assertEqual(counts(en)[3], 6)

    def test_markdown_links_resolve(self) -> None:
        link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
        broken: list[str] = []
        for md in sorted(ROOT.rglob("*.md")):
            if ".git" in md.parts:
                continue
            text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.DOTALL)
            for target in link_re.findall(text):
                clean = target.strip("<>").split("#", 1)[0]
                if not clean or re.match(r"^[a-z]+://", clean):
                    continue
                if not (md.parent / clean).resolve().exists():
                    broken.append(f"{md.relative_to(ROOT)} -> {target}")
        self.assertEqual([], broken)

    def test_verify_suite_script_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "verify_suite.py")],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"verify_suite.py failed:\n{proc.stdout}\n{proc.stderr}")
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["status"], "PASS")
        self.assertEqual(payload["errors"], [])
        self.assertEqual(payload["checks"]["iclr_cases_matched"], 500)
        self.assertEqual(payload["checks"]["embedded_gallery_candidates"], 284)
        self.assertEqual(payload["checks"]["embedded_gallery_missing_previews"], 0)
        self.assertGreaterEqual(payload["checks"]["embedded_gallery_roundtrip_selected"], 1)

    def test_latex_table_builder_zero_vlines(self) -> None:
        sys.path.insert(0, str(SCRIPTS_DIR))
        import latex_table_builder as ltb

        tex = ltb.build_ablation_matrix_table(
            factor_headers=["Comp A", "Comp B"],
            rows=[
                {"config": "Baseline", "flags": [False, False], "score": 71.2},
                {"config": "+ Component A", "flags": [True, False], "score": 74.8},
                {"config": "+ Component A + B", "flags": [True, True], "score": 77.4, "highlight": True},
            ],
            caption="Synthetic ablation check.",
            label="tab:smoke",
        )
        self.assertIn(r"\toprule", tex)
        self.assertIn(r"\bottomrule", tex)
        self.assertNotIn("|", tex)

    def test_public_redaction_and_double_blind_hygiene(self) -> None:
        forbidden = (
            re.compile(r"[A-Za-z]:\\Users\\"),
            re.compile(r"(?<!\w)/Users/[A-Za-z0-9._-]+/"),
            re.compile(r"(?<!\w)/home/[A-Za-z0-9._-]+/"),
            re.compile(r"(?<!\w)/data/[A-Za-z0-9._-]+/"),
            re.compile(r"(?<!\w)/fdata/[A-Za-z0-9._-]+/"),
            re.compile(r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})\b"),
            re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b"),
            re.compile(r"BEGIN (?:RSA |OPENSSH )?PRIVATE KEY"),
            re.compile(r"lijinyang-server|SleepPG|SleepBand|ChronoMoT|paper_acl_lagbias|manuscript_nature\.tex"),
        )
        text_suffixes = {".md", ".py", ".yaml", ".yml", ".tex", ".json", ".ps1", ".sh"}
        leaks: list[str] = []
        for path in sorted(ROOT.rglob("*")):
            if (
                ".git" in path.parts
                or "__pycache__" in path.parts
                or not path.is_file()
                or path.suffix.lower() not in text_suffixes
                or path.resolve() == Path(__file__).resolve()
            ):
                continue
            content = path.read_text(encoding="utf-8", errors="replace")
            for pat in forbidden:
                m = pat.search(content)
                if m:
                    leaks.append(f"{path.relative_to(ROOT)} matched '{m.group(0)}'")
        self.assertEqual([], leaks)


if __name__ == "__main__":
    unittest.main()
