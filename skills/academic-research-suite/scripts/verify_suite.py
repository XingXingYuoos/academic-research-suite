#!/usr/bin/env python3
"""Self-verification suite for standalone academic-research-suite (stdlib only)."""

from __future__ import annotations

import json
import os
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

BANNED_TERMS = (
    "闭环", "闭合", "升维", "抓手", "底账", "底座", "气口", "合流",
    "护城河", "压测场", "压测轨", "大百科", "四断层", "前置排雷",
    "牢牢钉死", "套壳", "报菜名", "大白话", "硬编", "蹚出路",
    "小儿科", "自嗨", "水论文", "牛逼", "震撼",
)

SECRET_PATTERNS = (
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
    re.compile(r"FEISHU_APP_SECRET\s*=\s*\S+"),
    re.compile(r"cli_[0-9a-f]{16}"),
)

JARGON_CLEAN_FILES = (
    "SKILL.md",
    "references/owner-paper-taste.md",
    "references/figure-gallery-workflow.md",
    "references/restrained-revision-and-compression.md",
    "references/texlite-bridge.md",
    "references/exemplar-dissection.md",
)


def check_frontmatter() -> list[str]:
    errors: list[str] = []
    skill_md = SKILL_ROOT / "SKILL.md"
    if not skill_md.is_file():
        return ["Missing SKILL.md"]
    text = skill_md.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return ["SKILL.md missing YAML frontmatter start"]
    end_idx = text.find("\n---", 4)
    if end_idx == -1:
        return ["SKILL.md missing YAML frontmatter end"]
    fm = text[4:end_idx]
    name_m = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
    desc_m = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
    if not name_m or name_m.group(1).strip() != "academic-research-suite":
        errors.append("Frontmatter name must be 'academic-research-suite'")
    if not desc_m:
        errors.append("Frontmatter missing single-line description")
    else:
        desc_val = desc_m.group(1).strip()
        if desc_val in (">-", ">", "|", "|-") or len(desc_val) < 40:
            errors.append("Frontmatter description must be a substantive single-line string")
    return errors


def check_markdown_links() -> list[str]:
    errors: list[str] = []
    md_files = [SKILL_ROOT / "SKILL.md", *sorted((SKILL_ROOT / "references").glob("*.md"))]
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in LINK_RE.finditer(text_no_code):
            target = match.group(1).strip()
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target_path = target.split("#", 1)[0].strip()
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                rel_md = md.relative_to(SKILL_ROOT)
                errors.append(f"Broken link in {rel_md}: '{target}' -> {resolved}")
    return errors


def check_secrets_and_jargon() -> list[str]:
    errors: list[str] = []
    for path in sorted(SKILL_ROOT.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        if path.suffix.lower() not in {".md", ".py", ".yaml", ".yml", ".tex", ".json", ".jsonl"}:
            continue
        if path.name == "verify_suite.py":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"Potential secret pattern {pat.pattern} matched in {path.relative_to(SKILL_ROOT)}")

    for rel in JARGON_CLEAN_FILES:
        p = SKILL_ROOT / rel
        if not p.is_file():
            errors.append(f"Missing expected file: {rel}")
            continue
        text = p.read_text(encoding="utf-8")
        hits = [term for term in BANNED_TERMS if term in text]
        if hits:
            errors.append(f"Banned terminology found in {rel}: {', '.join(hits)}")
    return errors


def check_embedded_figure_gallery() -> tuple[list[str], dict[str, object]]:
    errors: list[str] = []
    info: dict[str, object] = {}
    fg_root = SKILL_ROOT / "figure_gallery"
    idx_path = fg_root / "data" / "reference_candidate_index.json"
    frontend_html = fg_root / "frontend" / "reference_gallery" / "index.html"
    cli_script = SKILL_ROOT / "scripts" / "figure_gallery.py"

    if not idx_path.is_file():
        return [f"Missing embedded candidate index: {idx_path}"], info
    if not frontend_html.is_file():
        errors.append(f"Missing embedded gallery frontend: {frontend_html}")
    if not cli_script.is_file():
        errors.append(f"Missing CLI wrapper: {cli_script}")

    index_data = json.loads(idx_path.read_text(encoding="utf-8"))
    candidates = index_data.get("candidates", [])
    missing_previews = [
        c.get("preview_path")
        for c in candidates
        if not c.get("preview_path") or not (fg_root / c["preview_path"]).is_file()
    ]
    info["embedded_gallery_candidates"] = len(candidates)
    info["embedded_gallery_missing_previews"] = len(missing_previews)
    if len(candidates) < 200:
        errors.append(f"Unexpectedly few embedded figure candidates: {len(candidates)}")
    if missing_previews:
        errors.append(f"Missing {len(missing_previews)} preview PNGs under figure_gallery/ (first: {missing_previews[0]})")

    # End-to-end CLI smoke test: query + isolated gallery/prefer/bundle
    proc_q = subprocess.run(
        [sys.executable, str(cli_script), "query", "--task", "multi-panel sleep staging performance", "--json"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if proc_q.returncode != 0:
        errors.append(f"figure_gallery.py query failed: {proc_q.stderr.strip()}")
    else:
        q_out = json.loads(proc_q.stdout)
        info["embedded_gallery_query_plot_type"] = q_out.get("resolved", {}).get("plot_type")
        info["embedded_gallery_query_candidates"] = q_out.get("available_candidates")
        if not q_out.get("available_candidates"):
            errors.append("figure_gallery.py query returned 0 available candidates")

    # Isolated session/prefer/bundle roundtrip in a temporary KB mirror (no writes inside skill folder)
    tmp_kb = Path(tempfile.mkdtemp(prefix="ars_fg_smoke_"))
    try:
        shutil.copytree(fg_root / "data", tmp_kb / "data")
        proc_g = subprocess.run(
            [
                sys.executable,
                str(cli_script),
                "--kb-root",
                str(tmp_kb),
                "gallery",
                "--plot-type",
                "benchmark_performance",
                "--limit",
                "5",
                "--session-id",
                "smoke_test",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        if proc_g.returncode != 0:
            errors.append(f"figure_gallery.py gallery failed: {proc_g.stderr.strip()}")
        else:
            proc_p = subprocess.run(
                [
                    sys.executable,
                    str(cli_script),
                    "--kb-root",
                    str(tmp_kb),
                    "prefer",
                    "--session",
                    "smoke_test",
                    "--like",
                    "B01",
                    "--select",
                    "B01",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            if proc_p.returncode != 0:
                errors.append(f"figure_gallery.py prefer failed: {proc_p.stderr.strip()}")
            else:
                proc_b = subprocess.run(
                    [
                        sys.executable,
                        str(cli_script),
                        "--kb-root",
                        str(tmp_kb),
                        "bundle",
                        "--session",
                        "smoke_test",
                        "--json",
                    ],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    check=False,
                )
                if proc_b.returncode != 0:
                    errors.append(f"figure_gallery.py bundle failed: {proc_b.stderr.strip()}")
                else:
                    b_out = json.loads(proc_b.stdout)
                    sel_count = len(b_out.get("selected_references", []))
                    info["embedded_gallery_roundtrip_selected"] = sel_count
                    if sel_count < 1:
                        errors.append("figure_gallery.py bundle exported 0 selected references")
    finally:
        shutil.rmtree(tmp_kb, ignore_errors=True)

    return errors, info


def check_scripts() -> tuple[list[str], dict[str, object]]:
    errors: list[str] = []
    info: dict[str, object] = {}

    py_files = [
        *sorted((SKILL_ROOT / "scripts").glob("*.py")),
        *sorted((SKILL_ROOT / "figure_gallery" / "agentfiguregallery").glob("*.py")),
    ]
    for py in py_files:
        try:
            py_compile.compile(str(py), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Syntax error in {py.name}: {exc}")

    # Test search_cases.py --stats
    utf8_env = {**os.environ, "PYTHONUTF8": "1"}
    search_script = SKILL_ROOT / "scripts" / "search_cases.py"
    proc = subprocess.run(
        [sys.executable, str(search_script), "--stats"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=utf8_env,
        check=False,
    )
    if proc.returncode != 0:
        errors.append(f"search_cases.py --stats failed: {proc.stderr.strip()}")
    else:
        stats = json.loads(proc.stdout)
        matched = stats.get("matched")
        info["iclr_cases_matched"] = matched
        if matched != 500:
            errors.append(f"Expected 500 ICLR cases, got {matched}")

    # Test validate_work_product.py --help
    val_script = SKILL_ROOT / "scripts" / "validate_work_product.py"
    proc_v = subprocess.run(
        [sys.executable, str(val_script), "--help"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if proc_v.returncode != 0:
        errors.append(f"validate_work_product.py --help failed: {proc_v.stderr.strip()}")

    # Test latex_table_builder.py import
    sys.path.insert(0, str(SKILL_ROOT / "scripts"))
    try:
        import latex_table_builder  # noqa: F401
        info["latex_table_builder_import"] = "ok"
    except Exception as exc:
        errors.append(f"latex_table_builder import failed: {exc}")

    # Check academic_plot_kit.py import (optional matplotlib on minimal envs)
    try:
        import academic_plot_kit  # noqa: F401
        info["academic_plot_kit_import"] = "ok"
    except ImportError as exc:
        info["academic_plot_kit_import"] = f"skipped_missing_dep ({exc})"
    except Exception as exc:
        errors.append(f"academic_plot_kit import failed: {exc}")

    fg_errors, fg_info = check_embedded_figure_gallery()
    errors.extend(fg_errors)
    info.update(fg_info)
    return errors, info


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    all_errors: list[str] = []
    all_errors.extend(check_frontmatter())
    all_errors.extend(check_markdown_links())
    all_errors.extend(check_secrets_and_jargon())
    script_errors, info = check_scripts()
    all_errors.extend(script_errors)

    summary = {
        "skill_root": str(SKILL_ROOT),
        "status": "PASS" if not all_errors else "FAIL",
        "reference_count": len(list((SKILL_ROOT / "references").iterdir())),
        "script_count": len(list((SKILL_ROOT / "scripts").glob("*.py"))),
        "template_count": len(list((SKILL_ROOT / "templates").iterdir())),
        "checks": info,
        "errors": all_errors,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if not all_errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
