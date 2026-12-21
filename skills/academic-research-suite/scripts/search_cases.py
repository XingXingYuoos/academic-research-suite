#!/usr/bin/env python3
"""Read-only search of the bundled ICLR case annotations (Python standard library)."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys


DATA = Path(__file__).resolve().parents[1] / "references" / "cases.jsonl"
DEPTH = {
    "excerpt": "焦点分支摘录核读",
    "extended": "焦点分支摘录核读；另查长段原文",
    "full": "完整焦点分支查看",
}
SCOPE = (
    "第三方公开归档的焦点诊断；2022/2023各250例。291例摘录、187例另查长段、"
    "22例完整焦点分支；非500篇全文/整论坛精读，未独立核验作者实验和改稿。"
    "分层样本不用于成功率或因果推断。"
)
SEARCH_FIELDS = (
    "case_id", "paper_title", "coarse_area", "issue_group", "core_concern",
    "observed_response", "followup_status", "assessment_and_conditional_advice",
    "material_scope_note", "author_reply_scope", "phase_note",
)


def positive_limit(value):
    number = int(value)
    if not 1 <= number <= 100:
        raise argparse.ArgumentTypeError("limit must be between 1 and 100")
    return number


def case_id(value):
    normalized = value.upper()
    if not re.fullmatch(r"C\d{3}", normalized):
        raise argparse.ArgumentTypeError("case ID must look like C077")
    return normalized


def summarize(rows):
    fields = ("year", "decision_class", "coarse_area", "viewing_depth", "followup_status")
    result = {
        field: dict(sorted(Counter(str(row[field]) for row in rows).items()))
        for field in fields
    }
    result["insufficient_for_substantive_reply_quality"] = sum(
        bool(row["insufficient_for_substantive_reply_quality"]) for row in rows
    )
    result["all_matched_author_posts_after_decision"] = sum(
        bool(row["all_matched_author_posts_after_decision"]) for row in rows
    )
    return result


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="All terms must occur in annotation text; case-insensitive")
    parser.add_argument("--case", action="append", default=[], type=case_id, help="Case ID; repeatable, union within IDs")
    parser.add_argument("--year", type=int, choices=[2022, 2023])
    parser.add_argument("--area", help="Substring of coarse area, e.g. 视觉")
    parser.add_argument("--outcome", choices=["accept", "reject"], help="Archived decision label; not response quality")
    parser.add_argument("--matched-followup", choices=["yes", "no"], help="Has matched reviewer followup notes; not problem resolution")
    parser.add_argument("--depth", choices=DEPTH, help="Reading depth, not paper/whole-forum coverage")
    parser.add_argument("--substantive", choices=["sufficient", "insufficient"], help="sufficient excludes known insufficient and all-after-decision cases; not scientific verification")
    parser.add_argument("--limit", type=positive_limit, default=5, help="Maximum returned cases (1–100), default 5")
    parser.add_argument("--json", action="store_true", help="Return all fields of matched records up to limit")
    parser.add_argument("--stats", action="store_true", help="Describe the entire filtered set; ignores limit and outputs JSON")
    args = parser.parse_args()

    rows = [json.loads(line) for line in DATA.read_text(encoding="utf-8").splitlines() if line.strip()]
    known_ids = {row["case_id"] for row in rows}
    missing = set(args.case) - known_ids
    if missing:
        parser.error("Unknown case ID(s): " + ", ".join(sorted(missing)))

    matches = []
    for row in rows:
        if args.case and row["case_id"] not in args.case:
            continue
        if args.year is not None and row["year"] != args.year:
            continue
        if args.area and args.area.casefold() not in row["coarse_area"].casefold():
            continue
        if args.outcome and row["decision_class"] != args.outcome:
            continue
        if args.depth and row["viewing_depth"] != DEPTH[args.depth]:
            continue
        if args.matched_followup and bool(row["matched_reviewer_followups"]) != (args.matched_followup == "yes"):
            continue
        limited = row["insufficient_for_substantive_reply_quality"] or row["all_matched_author_posts_after_decision"]
        if args.substantive and bool(limited) != (args.substantive == "insufficient"):
            continue
        searchable = " ".join(str(row.get(field, "")) for field in SEARCH_FIELDS).casefold()
        if not all(term.casefold() in searchable for term in args.terms):
            continue
        matches.append(row)

    matches.sort(key=lambda row: row["case_id"])
    if args.stats:
        print(json.dumps({"scope": SCOPE, "matched": len(matches), "counts": summarize(matches)}, ensure_ascii=False, indent=2))
    elif args.json:
        print(json.dumps({"scope": SCOPE, "matched": len(matches), "returned": min(len(matches), args.limit), "records": matches[:args.limit]}, ensure_ascii=False, indent=2))
    else:
        print(SCOPE)
        print(f"匹配 {len(matches)} 例，显示 {min(len(matches), args.limit)} 例；按案例编号排序，不按效果排名。")
        for row in matches[:args.limit]:
            print(f"\n{row['case_id']} | {row['year']} | {row['coarse_area']} | 归档决定={row['decision_class']}")
            for label, field in [
                ("核心问题", "core_concern"), ("观察回应", "observed_response"),
                ("后续", "followup_status"), ("条件建议", "assessment_and_conditional_advice"),
                ("证据状态", "evidence_status"), ("阅读深度", "viewing_depth"),
                ("匹配范围", "author_reply_scope"), ("材料边界", "material_scope_note"),
            ]:
                print(f"{label}：{row[field]}")
            print(f"作者匹配帖全部在决定后：{row['all_matched_author_posts_after_decision']}")
            print(f"不足评价实质回复：{row['insufficient_for_substantive_reply_quality']}")
            print(f"论坛：{row['source_url']}")
            print(f"焦点评审：{row['focus_review_url']}")
            for label, field in [("作者帖", "author_note_urls"), ("评审后续", "reviewer_followup_urls")]:
                for url in row[field]:
                    print(f"{label}：{url}")


if __name__ == "__main__":
    main()
