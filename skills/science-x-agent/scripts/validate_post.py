#!/usr/bin/env python3
"""Validate a bilingual post artifact without external dependencies.

This is intentionally conservative: CJK characters and emoji are counted as
weight 2, URLs as weight 23, and other characters as weight 1. It is a guardrail,
not a replacement for X's final UI count.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s]+")
MAX_WEIGHT = 280
ALLOWED_SOURCE_TYPES = {"original_research", "first_party", "secondary"}
REQUIRED_REVIEWERS = {"scientific", "example", "public_reader", "x_editor", "personal_voice"}
ARTICLE_REVIEWERS = {"scientific", "example", "public_reader", "x_editor", "natural_voice"}


def char_weight(text: str) -> int:
    total = 0
    pos = 0
    for match in URL_RE.finditer(text):
        total += sum(_codepoint_weight(ch) for ch in text[pos:match.start()])
        total += 23
        pos = match.end()
    total += sum(_codepoint_weight(ch) for ch in text[pos:])
    return total


def _codepoint_weight(ch: str) -> int:
    code = ord(ch)
    if (
        0x2E80 <= code <= 0x9FFF
        or 0xAC00 <= code <= 0xD7AF
        or 0xF900 <= code <= 0xFAFF
        or 0x1F000 <= code <= 0x1FAFF
    ):
        return 2
    return 1


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def english_words(text: str) -> int:
    return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b", text, flags=re.UNICODE))


def chinese_characters(text: str) -> int:
    return sum(1 for ch in text if 0x3400 <= ord(ch) <= 0x9FFF)


def article_text(data: dict, language: str) -> str:
    field = f"article_{language}"
    continuation = data.get(f"article_{language}_continuation", "")
    return data.get(field, "") + ("\n\n" + continuation if continuation else "")


def validate(data: dict, article_mode: bool = False) -> list[str]:
    errors: list[str] = []
    fields = ("target_account", "sources")
    if article_mode or "article_english" in data or "article_chinese" in data:
        fields += ("article_english", "article_chinese", "promo_english", "promo_chinese")
    else:
        fields += ("english", "chinese")
    for field in fields:
        if not data.get(field):
            errors.append(f"missing required field: {field}")
    if data.get("sources") and not isinstance(data["sources"], list):
        errors.append("sources must be a list")
    elif isinstance(data.get("sources"), list):
        if not data["sources"]:
            errors.append("at least one verified source is required")
        for index, source in enumerate(data["sources"]):
            if not isinstance(source, dict):
                errors.append(f"source {index} must be an object")
                continue
            for field in ("title", "url", "source_type", "supports"):
                if not source.get(field):
                    errors.append(f"source {index} missing field: {field}")
            if source.get("source_type") not in ALLOWED_SOURCE_TYPES:
                errors.append(f"source {index} has invalid source_type")
            if source.get("url") and not str(source["url"]).startswith(("https://", "http://")):
                errors.append(f"source {index} URL must be http(s)")
    article_present = "article_english" in data or "article_chinese" in data
    if article_present or article_mode:
        en_words = english_words(article_text(data, "english"))
        zh_chars = chinese_characters(article_text(data, "chinese"))
        for language in ("promo_english", "promo_chinese"):
            weight = char_weight(data.get(language, ""))
            if weight > MAX_WEIGHT:
                errors.append(f"{language} exceeds promotional weighted limit: {weight}>{MAX_WEIGHT}")
    else:
        for language in ("english", "chinese"):
            if language in data:
                weight = char_weight(data[language])
                if weight > MAX_WEIGHT:
                    errors.append(f"{language} exceeds conservative weighted limit: {weight}>{MAX_WEIGHT}")
    if data.get("unresolved_material_error"):
        errors.append("unresolved material scientific error blocks publication")
    if data.get("revision_round", 0) > 2:
        errors.append("maximum of two revision rounds exceeded")
    review_gate = data.get("review_gate", {})
    if review_gate:
        required_reviewers = ARTICLE_REVIEWERS if article_present or article_mode else REQUIRED_REVIEWERS
        missing = required_reviewers - set(review_gate)
        if missing:
            errors.append("missing specialist review statuses: " + ", ".join(sorted(missing)))
        for reviewer, status in review_gate.items():
            if reviewer in required_reviewers and status != "pass":
                errors.append(f"review gate not passed: {reviewer}")
        if review_gate.get("meta") != "pass":
            errors.append("meta review gate not passed")
    if data.get("test_only"):
        errors.append("test-only artifact cannot be published")
    if data.get("approval_status") in {"approved_english", "approved_chinese", "approved_both"}:
        approved = data.get("approved_hashes", {})
        approval_fields = ("article_english", "article_chinese", "promo_english", "promo_chinese") if article_present else ("english", "chinese")
        if data["approval_status"] == "approved_english":
            approval_fields = tuple(field for field in approval_fields if field.endswith("english"))
        elif data["approval_status"] == "approved_chinese":
            approval_fields = tuple(field for field in approval_fields if field.endswith("chinese"))
        for language in approval_fields:
            approval_text = article_text(data, language.removeprefix("article_")) if language.startswith("article_") else data.get(language, "")
            if language in data and not approved.get(language):
                errors.append(f"missing approval hash for {language}")
            elif language in data and approved.get(language) != sha256(approval_text):
                errors.append(f"{language} changed after approval; renewed approval required")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    args = parser.parse_args()
    data = json.loads(args.artifact.read_text(encoding="utf-8"))
    errors = validate(data)
    result = {
        "valid": not errors,
        "errors": errors,
        "article_word_count": english_words(article_text(data, "english")),
        "article_chinese_character_count": chinese_characters(article_text(data, "chinese")),
        "promo_weights": {lang: char_weight(data.get(f"promo_{lang}", "")) for lang in ("english", "chinese")},
        "hashes": {lang: sha256(data.get(lang, "")) for lang in ("english", "chinese")},
        "article_hashes": {lang: sha256(article_text(data, lang)) for lang in ("english", "chinese")},
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
