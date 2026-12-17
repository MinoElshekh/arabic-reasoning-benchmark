"""Apply Mino's review decisions to the question set.

The review sheet (tools/build_review_sheet.py) exports a JSON file. This tool
reads it and writes the decisions into data/questions/*.jsonl:

  reviewed    -> review.status = "reviewed", reviewer = her name, date = the day she approved
  rejected    -> review.status = "rejected", with her reason
  needs_edit  -> stays "draft", with a note saying what to fix

Nothing else sets those fields. An item cannot be marked reviewed without a
reviewer name, and a rejection cannot be recorded without a reason.

  python3 tools/apply_review.py --decisions review/decisions-batch-01.json --dry-run
  python3 tools/apply_review.py --decisions review/decisions-batch-01.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from review_lib import apply_decisions, load_all, write_all  # noqa: E402


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--decisions", required=True, help="JSON file exported from the review sheet")
    parser.add_argument("--reviewer", default=None, help="reviewer name, defaults to the name in the file")
    parser.add_argument("--date", default=None, help="review date (YYYY-MM-DD), defaults to the file's date")
    parser.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    args = parser.parse_args(argv[1:])

    payload = json.loads(pathlib.Path(args.decisions).read_text(encoding="utf-8"))
    reviewer = (args.reviewer or payload.get("reviewer") or "").strip()
    date = (args.date or payload.get("date") or "").strip()
    decisions = payload.get("decisions") or []

    if not reviewer:
        print("refusing: no reviewer name. An item cannot be marked reviewed without one.")
        return 1
    if not date:
        print("refusing: no review date.")
        return 1
    if not decisions:
        print("nothing to apply: the file has no decisions.")
        return 1

    records_by_stem = load_all(ROOT)
    before = {r["id"]: r["review"]["status"] for records in records_by_stem.values() for r in records}
    records_by_stem, applied, problems = apply_decisions(records_by_stem, decisions, reviewer, date)
    after = {r["id"]: r["review"]["status"] for records in records_by_stem.values() for r in records}

    if problems:
        print("some decisions were not applied:")
        for problem in problems:
            print(" -", problem)
    if not applied:
        print("no decisions applied.")
        return 1 if problems else 0

    reviewed = [q for q in applied if after[q] == "reviewed"]
    rejected = [q for q in applied if after[q] == "rejected"]
    needs_edit = [q for q in applied if after[q] == "draft"]

    if args.dry_run:
        print(f"dry run: would apply {len(applied)} decisions ({len(reviewed)} reviewed, {len(rejected)} rejected, {len(needs_edit)} to edit)")
        for qid in applied:
            print(f"  {qid}: {before[qid]} -> {after[qid]}")
        return 0 if not problems else 1

    write_all(ROOT, records_by_stem)

    log_path = ROOT / "review" / "log.jsonl"
    log_path.parent.mkdir(exist_ok=True)
    with log_path.open("a", encoding="utf-8") as fh:
        for qid in applied:
            fh.write(json.dumps({"id": qid, "reviewer": reviewer, "date": date,
                                 "from": before[qid], "to": after[qid]}, ensure_ascii=False) + "\n")

    print(f"applied {len(applied)} decisions by {reviewer} on {date}: "
          f"{len(reviewed)} reviewed, {len(rejected)} rejected, {len(needs_edit)} kept as draft with a note")
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
