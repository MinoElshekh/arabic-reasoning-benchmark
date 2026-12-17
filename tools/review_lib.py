"""Shared helpers for the review workflow.

Items are reviewed in batches of 25, in a fixed order: the four domains are
interleaved so every batch covers logic, maths, science and general knowledge.
Approving an item in the sheet is what turns it into `reviewed` in Mino's name;
nothing else in the repository may set that status.
"""
from __future__ import annotations

import json
import pathlib

DOMAIN_FILES = ["logic", "math", "science", "general_knowledge"]
BATCH_SIZE = 25
VALID_DECISIONS = {"reviewed", "rejected", "needs_edit"}


def load_all(root: pathlib.Path) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for stem in DOMAIN_FILES:
        path = root / "data" / "questions" / f"{stem}.jsonl"
        out[stem] = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return out


def ordered_for_review(records_by_stem: dict[str, list[dict]]) -> list[tuple[str, dict]]:
    """Interleave the domains, keeping id order inside each domain."""
    ordered: list[tuple[str, dict]] = []
    longest = max(len(v) for v in records_by_stem.values())
    for position in range(longest):
        for stem in DOMAIN_FILES:
            records = records_by_stem[stem]
            if position < len(records):
                ordered.append((stem, records[position]))
    return ordered


def batch_slice(ordered: list[tuple[str, dict]], batch: int) -> list[tuple[str, dict]]:
    start = (batch - 1) * BATCH_SIZE
    return ordered[start:start + BATCH_SIZE]


def apply_decisions(
    records_by_stem: dict[str, list[dict]],
    decisions: list[dict],
    reviewer: str,
    date: str,
) -> tuple[dict[str, list[dict]], list[str], list[str]]:
    """Return (updated records, applied ids, problems). Pure: no files written."""
    problems: list[str] = []
    applied: list[str] = []
    by_id = {record["id"]: record for records in records_by_stem.values() for record in records}
    for decision in decisions:
        qid = decision.get("id")
        status = decision.get("status")
        note = (decision.get("note") or "").strip()
        if qid not in by_id:
            problems.append(f"unknown id: {qid}")
            continue
        if status not in VALID_DECISIONS:
            problems.append(f"{qid}: unknown decision {status!r}")
            continue
        if status == "reviewed" and not reviewer.strip():
            problems.append(f"{qid}: cannot mark reviewed without a reviewer name")
            continue
        if status == "rejected" and not note:
            problems.append(f"{qid}: a rejection needs a note saying why")
            continue
        record = by_id[qid]
        if status == "reviewed":
            record["review"] = {"status": "reviewed", "reviewer": reviewer.strip(), "date": date, "notes": note or None}
        elif status == "rejected":
            record["review"] = {"status": "rejected", "reviewer": reviewer.strip(), "date": date, "notes": note}
        else:
            record["review"] = {
                "status": "draft",
                "reviewer": None,
                "date": None,
                "notes": f"يحتاج تعديلًا (مراجعة {date}): {note}" if note else f"يحتاج تعديلًا (مراجعة {date})",
            }
        applied.append(qid)
    return records_by_stem, applied, problems


def write_all(root: pathlib.Path, records_by_stem: dict[str, list[dict]]) -> None:
    for stem, records in records_by_stem.items():
        path = root / "data" / "questions" / f"{stem}.jsonl"
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
