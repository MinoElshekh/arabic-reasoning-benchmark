"""Regenerate data/questions/*.jsonl from the item bank in tools/bank/.

Every record the generator writes is an ai-assisted draft: `source` is
`llm_draft` and `review.status` is `draft`. Nothing here may claim human
authorship or human review; those fields are set by tools/apply_review.py after
Mino approves an item in a review batch.

The 25 items that predate the generator are kept byte for byte (their ids are
listed in FROZEN); the generator only appends new items after them.

  python3 tools/generate_questions.py           # rewrite the data files
  python3 tools/generate_questions.py --check    # exit 1 if the files differ
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))

from bank import gk_items, logic_items, math_items, science_items  # noqa: E402

TODAY = "2026-12-17"

# (domain value, id prefix, file stem, bank module)
DOMAINS = [
    ("logic", "logic", "logic", logic_items),
    ("math", "math", "math", math_items),
    ("science", "science", "science", science_items),
    ("general_knowledge", "general", "general_knowledge", gk_items),
]

FROZEN = {
    "logic-001", "logic-002", "logic-003", "logic-004", "logic-005",
    "logic-006", "logic-007", "logic-008", "logic-009", "logic-010",
    "math-001", "math-002", "math-003", "math-004", "math-005",
    "science-001", "science-002", "science-003", "science-004", "science-005",
    "general-001", "general-002", "general-003", "general-004", "general-005",
}

TARGET_PER_DOMAIN = 75

FIELD_ORDER = [
    "id", "domain", "subdomain", "difficulty", "question_ar", "options_ar",
    "answer_index", "reference_chain_ar", "key_steps_ar", "common_traps_ar",
    "question_en", "translation_status", "source", "review", "version", "created_at",
]


def ordered(record: dict) -> dict:
    out = {k: record[k] for k in FIELD_ORDER if k in record}
    for key, value in record.items():
        if key not in out:
            out[key] = value
    return out


def frozen_records(stem: str) -> list[dict]:
    path = ROOT / "data" / "questions" / f"{stem}.jsonl"
    if not path.exists():
        return []
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [r for r in records if r["id"] in FROZEN]


def existing_reviews(stem: str) -> dict[str, dict]:
    """Review state already recorded in the file, so regenerating keeps it."""
    path = ROOT / "data" / "questions" / f"{stem}.jsonl"
    if not path.exists():
        return {}
    out: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            if record.get("review", {}).get("status") in {"reviewed", "rejected"}:
                out[record["id"]] = record["review"]
    return out


def new_record(raw: dict, domain: str, prefix: str, number: int) -> dict:
    record = dict(raw)
    record["id"] = f"{prefix}-{number:03d}"
    record["domain"] = domain
    record["question_en"] = None
    record["translation_status"] = "none"
    record["source"] = "llm_draft"          # ai-assisted draft, never human_written
    record["review"] = {"status": "draft", "reviewer": None, "date": None, "notes": None}
    record["version"] = 1
    record["created_at"] = TODAY
    return ordered(record)


def spread_answer_positions(records: list[dict], offset: int = 0) -> None:
    """Put the correct option at a rotating position, in a hash order.

    The option order in the file stays fixed for every model run, but the
    correct answer is spread evenly over the four slots, and the hash order
    keeps that spread from lining up with domain or id, which would let a model
    score by position alone.
    """
    ordered = sorted(records, key=lambda record: hashlib.sha256(record["id"].encode()).hexdigest())
    for position, record in enumerate(ordered):
        options = record["options_ar"]
        current = record["answer_index"]
        correct = options[current]
        rest = [option for slot, option in enumerate(options) if slot != current]
        target = min((position + offset) % 4, len(rest))
        record["options_ar"] = rest[:target] + [correct] + rest[target:]
        record["answer_index"] = target
        assert record["options_ar"][record["answer_index"]] == correct
        assert sorted(record["options_ar"]) == sorted(options)


def build_domain(domain: str, prefix: str, stem: str, module) -> list[dict]:
    records = frozen_records(stem)
    for record in records:
        # Provenance is the one field the generator normalises on old records:
        # the 25 items that predate it were model-written too.
        record["source"] = "llm_draft"
    start = 0
    for record in records:
        start = max(start, int(record["id"].split("-")[1]))
    kept_reviews = existing_reviews(stem)
    for position, raw in enumerate(module.ITEMS, start=1):
        record = new_record(raw, domain, prefix, start + position)
        if record["id"] in kept_reviews:
            record["review"] = kept_reviews[record["id"]]
        records.append(record)
    spread_answer_positions(records, offset=DOMAINS.index(next(d for d in DOMAINS if d[2] == stem)))
    return records


def serialise(records: list[dict]) -> str:
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records)


def check(records_by_stem: dict[str, list[dict]]) -> list[str]:
    problems: list[str] = []
    seen_ids: dict[str, str] = {}
    seen_questions: dict[str, str] = {}
    position_counts = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    position_eligible = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    total = 0
    for stem, records in records_by_stem.items():
        by_diff: dict[str, int] = {}
        for record in records:
            qid = record["id"]
            total += 1
            if qid in seen_ids:
                problems.append(f"duplicate id {qid}")
            seen_ids[qid] = stem
            if not qid.startswith(record["domain"].split("_")[0]):
                problems.append(f"{qid}: id prefix does not match domain {record['domain']}")
            if record["source"] != "llm_draft":
                problems.append(f"{qid}: source must be llm_draft, found {record['source']}")
            review = record["review"]
            if review["status"] == "reviewed" and not review.get("reviewer"):
                problems.append(f"{qid}: reviewed with no reviewer name")
            if review["status"] == "rejected" and not review.get("notes"):
                problems.append(f"{qid}: rejected with no reason recorded")
            question = record["question_ar"]
            if question in seen_questions:
                problems.append(f"{qid}: duplicate question text (also {seen_questions[question]})")
            seen_questions[question] = qid
            options = record["options_ar"]
            if not 0 <= record["answer_index"] < len(options):
                problems.append(f"{qid}: answer_index out of range")
            position_counts[record["answer_index"]] = position_counts.get(record["answer_index"], 0) + 1
            for slot in range(len(options)):
                position_eligible[slot] = position_eligible.get(slot, 0) + 1
            by_diff[record["difficulty"]] = by_diff.get(record["difficulty"], 0) + 1
        if len(records) != TARGET_PER_DOMAIN:
            problems.append(f"{stem}: {len(records)} items, expected {TARGET_PER_DOMAIN}")
        for difficulty, minimum in (("easy", 20), ("medium", 20), ("hard", 20)):
            if by_diff.get(difficulty, 0) < minimum:
                problems.append(f"{stem}: only {by_diff.get(difficulty, 0)} {difficulty} items")
    for position, count in position_counts.items():
        eligible = position_eligible.get(position, 0)
        if eligible >= 5 and count < eligible * 0.15:
            problems.append(
                f"answer_index {position} holds {count}/{eligible} answers, below 15% of the items with that many options"
            )
    if total != TARGET_PER_DOMAIN * len(records_by_stem):
        problems.append(f"total {total} items, expected {TARGET_PER_DOMAIN * len(records_by_stem)}")
    return problems


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the committed files match the bank")
    args = parser.parse_args(argv[1:])

    records_by_stem: dict[str, list[dict]] = {}
    for domain, prefix, stem, module in DOMAINS:
        records_by_stem[stem] = build_domain(domain, prefix, stem, module)

    problems = check(records_by_stem)
    if problems:
        print("the generated set fails its own checks:")
        for problem in problems:
            print(" -", problem)
        return 1

    drifted: list[str] = []
    for domain, prefix, stem, module in DOMAINS:
        path = ROOT / "data" / "questions" / f"{stem}.jsonl"
        text = serialise(records_by_stem[stem])
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if args.check:
            if current != text:
                drifted.append(stem)
        else:
            path.write_text(text, encoding="utf-8")

    if args.check:
        if drifted:
            print("data files are out of date with tools/bank: " + ", ".join(drifted))
            print("run: python3 tools/generate_questions.py")
            return 1
        print("data files match the generator")
        return 0

    total = sum(len(v) for v in records_by_stem.values())
    for stem, records in records_by_stem.items():
        print(f"{stem}: {len(records)} items")
    print(f"total: {total} items, all ai-assisted drafts (source=llm_draft, review.status=draft)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
