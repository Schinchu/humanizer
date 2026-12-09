#!/usr/bin/env python3
"""Demo: scan an unedited AI-sounding draft and an edited version of the same piece.

    python demo/run_demo.py

Offline, standard library only. The scan is advisory: it points at sentences worth a second look.
It is not an AI detector and says nothing about who wrote a text.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAN = ROOT / "skills" / "humanizer" / "scripts" / "ai_tell_scan.py"
DRAFTS = [("BEFORE: unedited draft", ROOT / "demo" / "ai-draft.md"),
          ("AFTER:  edited with real specifics", ROOT / "demo" / "edited-draft.md")]


def scan(path: Path) -> dict:
    proc = subprocess.run([sys.executable, "-B", str(SCAN), str(path)], capture_output=True, text=True,
                          encoding="utf-8")
    return json.loads(proc.stdout)


def main() -> int:
    for title, path in DRAFTS:
        r = scan(path)
        k = r["per_1000_words"]
        print(f"\n=== {title}  ({path.relative_to(ROOT)}) ===")
        print(f"advisory rating: {r['advisory_rating']}   words: {r['words_analyzed']}")
        print(f"per 1000 words: significance markers {k['significance_markers']}, banned lexemes "
              f"{k['banned_lexemes']}, em dashes {k['em_dashes']}, aphorism candidates {k['aphorism_candidates']}")
        print(f"connective openers: {r['connective_openers_pct']}%   participial openers: {r['participial_openers_pct']}%")
        for f in r["flagged_sentences"][:6]:
            print(f"  - [{f['tell']}] {f['text'][:90]}")
    print("\nA lower rating is a side effect of better, more specific writing; it is not the goal.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
