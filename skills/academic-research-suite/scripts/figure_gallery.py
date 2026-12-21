#!/usr/bin/env python3
"""Self-contained AgentFigureGallery CLI embedded directly inside academic-research-suite.

Pure Python 3.10+ standard library (zero third-party dependencies).
Uses the bundled `figure_gallery/` knowledge base (engine + web gallery + 284 curated previews)
by default so the skill works completely standalone on Windows, Linux, and macOS.
Optionally pass `--kb-root <dir>` or set `ACADEMIC_SUITE_FIGURE_KB_ROOT` to point at a larger
external pack (e.g., the 16k+ `full-public` pack).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
BUNDLED_KB_ROOT = SKILL_ROOT / "figure_gallery"


def main() -> int:
    argv = list(sys.argv[1:])
    kb_override = os.environ.get("ACADEMIC_SUITE_FIGURE_KB_ROOT", "").strip()

    if "--kb-root" in argv:
        idx = argv.index("--kb-root")
        if idx + 1 >= len(argv):
            raise SystemExit("--kb-root requires a directory path.")
        kb_override = argv[idx + 1]
        del argv[idx : idx + 2]

    resolved_root = (
        Path(kb_override).expanduser().resolve()
        if kb_override
        else BUNDLED_KB_ROOT.resolve()
    )

    # Pin in-process env vars so the embedded AgentFigureGallery engine always resolves cleanly
    # to the bundled KB (or explicit override) without colliding with legacy external env vars.
    os.environ["AGENT_FIGURE_GALLERY_ROOT"] = str(resolved_root)
    os.environ["DRAWING_KB_ROOT"] = str(resolved_root)

    if str(BUNDLED_KB_ROOT) not in sys.path:
        sys.path.insert(0, str(BUNDLED_KB_ROOT))

    sys.argv = [sys.argv[0], *argv]
    from agentfiguregallery.cli import main as afg_main

    return int(afg_main() or 0)


if __name__ == "__main__":
    raise SystemExit(main())
