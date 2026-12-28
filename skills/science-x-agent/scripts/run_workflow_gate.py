#!/usr/bin/env python3
"""Run the deterministic safety gate for a final bilingual post.

The language-model agents perform research and review; this script enforces
the non-negotiable workflow invariants before human approval or publication.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from validate_post import validate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--reviews", type=Path, help="directory containing specialist/meta review JSON files")
    parser.add_argument("--max-rounds", type=int, default=2)
    args = parser.parse_args()
    data = json.loads(args.artifact.read_text(encoding="utf-8"))
    errors = validate(data)
    if data.get("revision_round", 0) > args.max_rounds:
        errors.append(f"revision round exceeds configured maximum: {args.max_rounds}")
    if args.reviews:
        prefix = args.artifact.stem.replace("-final", "")
        natural = "article_english" in data or "article_chinese" in data
        required = {
            "scientific": "scientific",
            "example": "example",
            "public_reader": "public-reader",
            "x_editor": "x-editor",
            ("natural_voice" if natural else "personal_voice"): ("natural-voice" if natural else "personal-voice"),
            "meta": "meta",
        }
        for role, stem in required.items():
            matches = list(args.reviews.glob(f"{prefix}-{stem}.json"))
            if not matches:
                errors.append(f"missing review artifact for {role}")
            else:
                review = json.loads(matches[0].read_text(encoding="utf-8"))
                if review.get("status") != "pass":
                    errors.append(f"review artifact is not pass: {role}")
    result = {"ready_for_human_approval": not errors, "errors": errors, "revision_round": data.get("revision_round", 0)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
