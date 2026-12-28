#!/usr/bin/env python3
"""Prepare a safe manual packet for long-form X publication.

No network calls and no publication occur. The packet preserves complete text
and gives the user a format-specific manual path.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "science-x-agent" / "scripts"))
from validate_post import article_text, validate  # noqa: E402


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    parser.add_argument("approval", type=Path)
    parser.add_argument("--language", choices=("english", "chinese"), default="english")
    parser.add_argument("--format", choices=("long_post", "article", "thread"), required=True)
    args = parser.parse_args()
    artifact = json.loads(args.artifact.read_text(encoding="utf-8"))
    approval = json.loads(args.approval.read_text(encoding="utf-8"))
    errors = validate(artifact, article_mode=True)
    language = args.language
    field = "article_english" if language == "english" else "article_chinese"
    text = article_text(artifact, language)
    if errors:
        print("blocked: " + "; ".join(errors), file=sys.stderr)
        return 1
    if approval.get("approval_status") not in {"approved_english", "approved_chinese", "approved_both"}:
        print("blocked: approval status is not valid", file=sys.stderr)
        return 1
    if approval.get("target_account") != artifact.get("target_account"):
        print("blocked: target account mismatch", file=sys.stderr)
        return 1
    if approval.get(field) != text or approval.get("approved_hashes", {}).get(field) != digest(text):
        print("blocked: exact article text does not match approval", file=sys.stderr)
        return 1
    if args.format == "long_post" and len(text) > 25000:
        print("blocked: article exceeds the documented desktop long-post limit; use an Article or thread", file=sys.stderr)
        return 1
    print(json.dumps({
        "mode": args.format,
        "language": language,
        "target_account": artifact["target_account"],
        "exact_text": text,
        "text_sha256": digest(text),
        "manual_steps": {
            "long_post": "Open X desktop or the eligible app, confirm the account and paste the complete text; click Post only after reviewing it.",
            "article": "Open X > Articles > Write, paste the complete text, verify headings and references, and click Publish only after reviewing it.",
            "thread": "Create a new thread and paste the pre-segmented text blocks in order; verify every block before clicking Post all. Do not silently omit text."
        }[args.format]
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
