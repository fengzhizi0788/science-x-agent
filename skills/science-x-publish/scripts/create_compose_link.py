#!/usr/bin/env python3
"""Create a manual X compose link only from an exact approved artifact."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "science-x-agent" / "scripts"))
from validate_post import validate  # noqa: E402


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path, help="final bilingual post JSON")
    parser.add_argument("approval", type=Path, help="approval JSON for the exact artifact")
    parser.add_argument("--language", choices=("english", "chinese"), default="english")
    args = parser.parse_args()

    artifact = json.loads(args.artifact.read_text(encoding="utf-8"))
    approval = json.loads(args.approval.read_text(encoding="utf-8"))
    errors = validate(artifact)
    if errors:
        print("blocked: artifact failed publication gates: " + "; ".join(errors), file=sys.stderr)
        return 1
    language = args.language
    field = f"promo_{language}" if "article_english" in artifact or "article_chinese" in artifact else language
    text = artifact.get(field, "")
    expected = approval.get("approved_hashes", {}).get(field)
    status = approval.get("approval_status")
    allowed = {"approved_english", "approved_chinese", "approved_both"}
    if status not in allowed:
        print("blocked: approval_status is not an approval status", file=sys.stderr)
        return 1
    if approval.get("target_account") != artifact.get("target_account"):
        print("blocked: target account changed after approval", file=sys.stderr)
        return 1
    if not approval.get("approved_at") or not approval.get("approved_by"):
        print("blocked: approval must include approved_at and approved_by", file=sys.stderr)
        return 1
    if approval.get(field) != text:
        print("blocked: approval record must preserve exact post text", file=sys.stderr)
        return 1
    if not text or not expected or digest(text) != expected:
        print("blocked: exact post text does not match approval hash", file=sys.stderr)
        return 1
    if status == "approved_english" and language != "english":
        print("blocked: Chinese was not approved", file=sys.stderr)
        return 1
    if status == "approved_chinese" and language != "chinese":
        print("blocked: English was not approved", file=sys.stderr)
        return 1
    print("https://x.com/intent/post?text=" + quote(text, safe=""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
