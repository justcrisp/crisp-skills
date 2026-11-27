#!/usr/bin/env python3
"""Validate an extraction JSON before it is accepted as a deliverable.

Checks fall into two classes:

  ERRORS   structural violations and gate violations — exit 1
  WARNINGS neutrality violations and weak evidence — exit 0 unless --strict

Usage:
    lint_output.py <extract.json> [--strict] [--roles DIRECTOR,DEV_EXEC,...]
"""
from __future__ import annotations

import argparse
import json
import re
import sys

DIMENSIONS = {"AUT", "ESC", "TOL", "QUA"}
STATUSES = {"active", "pending_review"}
RULE_ID_RE = re.compile(r"^[A-Z][A-Z_]{1,9}-(AUT|ESC|TOL|QUA)-\d{3}$")
TOP_KEYS = ("schema_version", "run", "rules", "evidence_index")

# Words that turn a factual restatement into an evaluation or a prescription.
# The list is Chinese because source logs are; add equivalents for other languages.
NEUTRALITY_WORDS = [
    "应该", "应当", "建议", "最佳", "更好", "不合理", "失误", "正确", "错误",
    "混乱", "高效", "优秀", "糟糕", "不专业", "疏忽", "能力不足",
    "需要改进", "可以优化", "不该", "问题是",
]

MIN_QUOTE_CHARS = 8


def load(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def check(doc: dict, roles: set[str] | None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for key in TOP_KEYS:
        if key not in doc:
            errors.append(f"missing top-level key: {key}")
    if errors:
        return errors, warnings

    evidence = doc.get("evidence_index") or []
    ev_ids = [e.get("evidence_id") for e in evidence]
    if len(ev_ids) != len(set(ev_ids)):
        dupes = sorted({i for i in ev_ids if ev_ids.count(i) > 1})
        errors.append(f"duplicate evidence_id: {dupes}")
    ev_by_id = {e.get("evidence_id"): e for e in evidence}

    for i, ev in enumerate(evidence):
        tag = ev.get("evidence_id") or f"#{i}"
        for field in ("source_file", "locator", "quote"):
            if not ev.get(field):
                errors.append(f"{tag}: evidence missing '{field}'")
        quote = (ev.get("quote") or "").strip()
        if quote and len(quote) < MIN_QUOTE_CHARS:
            warnings.append(f"{tag}: quote shorter than {MIN_QUOTE_CHARS} chars — too weak to verify")
        if quote.endswith("…") or quote.endswith("..."):
            warnings.append(f"{tag}: quote is truncated — mark elision with '…' inside, not at the end")

    # Same sentence cited twice is one piece of evidence, not two.
    seen: dict[tuple[str, str], str] = {}
    for ev in evidence:
        key = (ev.get("source_file", ""), (ev.get("quote") or "").strip())
        if not key[1]:
            continue
        if key in seen:
            warnings.append(
                f"{ev.get('evidence_id')} duplicates the quote of {seen[key]} — "
                f"counts as 1 independent piece, not 2"
            )
        else:
            seen[key] = ev.get("evidence_id", "?")

    rules = doc.get("rules") or []
    if not isinstance(rules, list):
        errors.append("'rules' must be a list")
        return errors, warnings

    ids = [r.get("rule_id") for r in rules]
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        errors.append(f"duplicate rule_id: {dupes}")

    active = pending = 0
    for i, rule in enumerate(rules):
        rid = rule.get("rule_id") or f"rule#{i}"
        if not RULE_ID_RE.match(rid):
            errors.append(f"{rid}: rule_id must look like ROLE-DIM-NNN (e.g. DEV-TOL-001)")

        role = rule.get("role")
        if not role:
            errors.append(f"{rid}: missing 'role'")
        elif roles and role not in roles:
            errors.append(f"{rid}: role '{role}' not in allowed set {sorted(roles)}")

        dim = rule.get("dimension")
        if dim not in DIMENSIONS:
            errors.append(f"{rid}: dimension must be one of {sorted(DIMENSIONS)}, got {dim!r}")

        status = rule.get("status")
        if status not in STATUSES:
            errors.append(f"{rid}: status must be one of {sorted(STATUSES)}, got {status!r}")

        count = rule.get("support_count")
        if not isinstance(count, int) or count < 0:
            errors.append(f"{rid}: support_count must be a non-negative integer")

        # The gate: fewer than 2 independent pieces of evidence may never be 'active'.
        if isinstance(count, int):
            if count >= 2 and status != "active":
                warnings.append(f"{rid}: support_count={count} but status={status!r} — could be promoted")
            if count < 2 and status == "active":
                errors.append(
                    f"{rid}: GATE VIOLATION — support_count={count} cannot be 'active'. "
                    f"Move to review_handoff."
                )
        if status == "active":
            active += 1
        elif status == "pending_review":
            pending += 1

        ev_refs = rule.get("evidence_ids") or []
        if not ev_refs:
            errors.append(f"{rid}: evidence_ids is empty — every rule needs at least one quote")
        for ref in ev_refs:
            if ref not in ev_by_id:
                errors.append(f"{rid}: evidence_id '{ref}' not found in evidence_index")

        # Neutrality: restate facts, never evaluate or prescribe.
        for field in ("statement", "implied_standard", "trigger", "basis"):
            text = rule.get(field)
            if not isinstance(text, str):
                continue
            for word in NEUTRALITY_WORDS:
                if word in text:
                    warnings.append(f"{rid}.{field}: contains '{word}' — rewrite as observed fact")

        if rule.get("confidence") == "B" and not rule.get("inference_gap"):
            warnings.append(f"{rid}: confidence B needs 'inference_gap' explaining the leap")

    print(f"rules: {len(rules)} total ({active} active, {pending} pending_review)")
    print(f"evidence: {len(evidence)} entries")
    return errors, warnings


def report(errors: list[str], warnings: list[str], strict: bool) -> None:
    if errors:
        print(f"\nERRORS ({len(errors)}):")
        for e in errors:
            print(f"  [E] {e}")
    if warnings:
        print(f"\nWARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  [W] {w}")
    if not errors and not warnings:
        print("\nOK: no errors, no warnings.")
        return
    if errors:
        print("\nRESULT: REJECTED")
    elif strict:
        print("\nRESULT: REJECTED (--strict turns warnings into failures)")
    else:
        print("\nRESULT: ACCEPTED with warnings")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extract_json")
    parser.add_argument("--strict", action="store_true", help="treat warnings as failures")
    parser.add_argument(
        "--roles",
        default="DIRECTOR,DEV_EXEC,DESIGN_EXEC,FEEDBACK_EXEC",
        help="comma-separated allowed role codes",
    )
    args = parser.parse_args()

    try:
        doc = load(args.extract_json)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read JSON: {exc}", file=sys.stderr)
        return 1

    roles = {r.strip() for r in args.roles.split(",") if r.strip()}
    errors, warnings = check(doc, roles)
    report(errors, warnings, args.strict)
    if errors:
        return 1
    if args.strict and warnings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
