"""Tests for provenance, the generator and the review workflow.

Run: python3 -m unittest discover -s tests
"""
from __future__ import annotations

import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_review_sheet  # noqa: E402
from review_lib import apply_decisions, batch_slice, load_all, ordered_for_review  # noqa: E402


def blank_record(qid: str, domain: str) -> dict:
    return {
        "id": qid,
        "domain": domain,
        "review": {"status": "draft", "reviewer": None, "date": None, "notes": None},
    }


class TestProvenance(unittest.TestCase):
    def test_every_item_is_an_ai_assisted_draft_or_a_recorded_review(self):
        for stem, records in load_all(ROOT).items():
            self.assertTrue(records, f"{stem} is empty")
            for record in records:
                self.assertEqual(record["source"], "llm_draft", record["id"])
                self.assertNotEqual(record["source"], "human_written")
                status = record["review"]["status"]
                self.assertIn(status, {"draft", "reviewed", "rejected"}, record["id"])
                if status == "reviewed":
                    self.assertTrue(record["review"]["reviewer"], record["id"])
                    self.assertTrue(record["review"]["date"], record["id"])
                if status == "rejected":
                    self.assertTrue(record["review"]["notes"], record["id"])

    def test_data_files_match_the_generator(self):
        result = subprocess.run(
            [sys.executable, "tools/generate_questions.py", "--check"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class TestReviewDecisions(unittest.TestCase):
    def setUp(self):
        self.records = {
            "logic": [blank_record("logic-001", "logic")],
            "math": [], "science": [], "general_knowledge": [],
        }

    def test_approval_records_the_reviewer_and_the_date(self):
        records, applied, problems = apply_decisions(
            self.records, [{"id": "logic-001", "status": "reviewed", "note": "واضح"}], "Mino", "2026-12-17"
        )
        review = records["logic"][0]["review"]
        self.assertEqual(problems, [])
        self.assertEqual(applied, ["logic-001"])
        self.assertEqual(review["status"], "reviewed")
        self.assertEqual(review["reviewer"], "Mino")
        self.assertEqual(review["date"], "2026-12-17")
        self.assertEqual(review["notes"], "واضح")

    def test_approval_without_a_reviewer_is_refused(self):
        records, applied, problems = apply_decisions(
            self.records, [{"id": "logic-001", "status": "reviewed", "note": ""}], "  ", "2026-12-17"
        )
        self.assertEqual(applied, [])
        self.assertTrue(problems)
        self.assertEqual(records["logic"][0]["review"]["status"], "draft")

    def test_rejection_needs_a_reason(self):
        records, applied, problems = apply_decisions(
            self.records, [{"id": "logic-001", "status": "rejected", "note": ""}], "Mino", "2026-12-17"
        )
        self.assertEqual(applied, [])
        self.assertTrue(any("note" in problem for problem in problems))
        self.assertEqual(records["logic"][0]["review"]["status"], "draft")

    def test_needs_edit_stays_a_draft_with_a_note(self):
        records, applied, problems = apply_decisions(
            self.records, [{"id": "logic-001", "status": "needs_edit", "note": "الصياغة"}], "Mino", "2026-12-17"
        )
        review = records["logic"][0]["review"]
        self.assertEqual(problems, [])
        self.assertEqual(review["status"], "draft")
        self.assertIn("الصياغة", review["notes"])
        self.assertIsNone(review["reviewer"])

    def test_unknown_id_is_reported(self):
        _, applied, problems = apply_decisions(
            self.records, [{"id": "logic-999", "status": "reviewed", "note": ""}], "Mino", "2026-12-17"
        )
        self.assertEqual(applied, [])
        self.assertTrue(any("unknown id" in problem for problem in problems))


class TestReviewSheet(unittest.TestCase):
    def setUp(self):
        self.ordered = ordered_for_review(load_all(ROOT))

    def test_every_item_appears_in_exactly_one_batch(self):
        ids = [record["id"] for _, record in self.ordered]
        self.assertEqual(len(ids), 300)
        self.assertEqual(len(set(ids)), 300)

    def test_a_batch_holds_twenty_five_items_and_mixes_domains(self):
        batch = batch_slice(self.ordered, 1)
        self.assertEqual(len(batch), 25)
        self.assertGreater(len({record["domain"] for _, record in batch}), 1)

    def test_sheet_card_shows_the_question_options_chain_and_traps(self):
        record = load_all(ROOT)["logic"][0]
        card = build_review_sheet.render_item(record)
        self.assertIn(record["question_ar"], card)
        self.assertIn(record["reference_chain_ar"][0], card)
        self.assertIn(record["common_traps_ar"][0], card)
        self.assertIn("option correct", card)


if __name__ == "__main__":
    unittest.main()
