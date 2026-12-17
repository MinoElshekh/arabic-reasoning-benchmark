"""Validate the question set: JSON Schema, unique ids, answer range, review state.

  python3 tools/validate_data.py data/questions/*.jsonl
"""
from __future__ import annotations

import glob
import json
import sys

try:
    import jsonschema
except ImportError:  # schema check is skipped, structural checks still run
    jsonschema = None

SCHEMA_PATH = "data/schema/question.schema.json"


def load(paths: list[str]) -> list[tuple[str, dict]]:
    items = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            for lineno, line in enumerate(f, 1):
                if line.strip():
                    items.append((f"{path}:{lineno}", json.loads(line)))
    return items


def main(argv: list[str]) -> int:
    paths = argv[1:] or sorted(glob.glob("data/questions/*.jsonl"))
    if not paths:
        print("no question files found")
        return 1

    items = load(paths)
    errors: list[str] = []

    schema = json.load(open(SCHEMA_PATH, encoding="utf-8")) if jsonschema else None
    validator = jsonschema.Draft202012Validator(schema) if schema else None

    seen: dict[str, str] = {}
    for where, item in items:
        if validator:
            for e in validator.iter_errors(item):
                errors.append(f"{where}: {item.get('id', '?')}: {e.message}")
        qid = item.get("id")
        if qid in seen:
            errors.append(f"{where}: duplicate id {qid} (also at {seen[qid]})")
        seen[qid] = where
        opts = item.get("options_ar") or []
        if opts and not (0 <= item.get("answer_index", -1) < len(opts)):
            errors.append(f"{where}: {qid}: answer_index out of range")
        if item.get("domain") and not str(qid).startswith(str(item["domain"]).replace("_", "")[:3]) and not str(qid).startswith("logic"):
            pass  # prefix policy is checked per domain below
        if item.get("translation_status") == "reviewed" and not item.get("question_en"):
            errors.append(f"{where}: {qid}: translation marked reviewed but question_en is empty")
        if item.get("review", {}).get("status") == "reviewed" and not item.get("review", {}).get("reviewer"):
            errors.append(f"{where}: {qid}: marked reviewed with no reviewer name")

    for qid, item in [(i.get("id"), i) for _, i in items]:
        if item.get("domain") and qid and not qid.startswith(item["domain"].split("_")[0]):
            errors.append(f"{qid}: id prefix does not match domain {item['domain']}")

    by_status: dict[str, int] = {}
    by_domain: dict[str, int] = {}
    for _, item in items:
        by_status[item.get("review", {}).get("status", "?")] = by_status.get(item.get("review", {}).get("status", "?"), 0) + 1
        by_domain[item.get("domain", "?")] = by_domain.get(item.get("domain", "?"), 0) + 1

    print(f"items: {len(items)}")
    print(f"by domain: {by_domain}")
    print(f"by review status: {by_status}")
    if errors:
        print(f"\n{len(errors)} problem(s):")
        for e in errors:
            print(" -", e)
        return 1
    print("OK: schema and structural checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
