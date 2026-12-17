"""Tests for the deterministic parts of the pipeline. Run: python3 -m unittest discover -s tests"""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from eval.judge import build_judge_messages, parse_judge_output  # noqa: E402
from eval.normalize import extract_answer, normalize, split_chain, step_coverage  # noqa: E402
from eval.score import score_item, summarize  # noqa: E402

QUESTIONS = [json.loads(l) for l in (ROOT / "data/questions/logic.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
BY_ID = {q["id"]: q for q in QUESTIONS}


class TestNormalize(unittest.TestCase):
    def test_alef_and_diacritics(self):
        self.assertEqual(normalize("الإجابةُ النهائيّة"), normalize("الاجابة النهائية"))

    def test_arabic_indic_digits(self):
        self.assertIn("5", normalize("الساعة ٥"))

    def test_answer_marker(self):
        opts = ["أحمد", "باسل", "كريم", "داوود"]
        self.assertEqual(extract_answer("خطوة أولى.\nالإجابة النهائية: باسل.", opts), 1)

    def test_answer_without_marker_uses_last_line(self):
        opts = ["أحمد", "باسل", "كريم", "داوود"]
        self.assertEqual(extract_answer("...\nباسل", opts), 1)

    def test_single_letter_options(self):
        opts = ["أ", "ب", "ج", "د", "هـ"]
        self.assertEqual(extract_answer("الإجابة النهائية: هـ", opts), 4)
        self.assertEqual(extract_answer("الإجابة النهائية: ب", opts), 1)

    def test_missing_answer_returns_none(self):
        self.assertIsNone(extract_answer("لم أستطع تحديد الإجابة.", ["أحمد", "باسل"]))

    def test_split_chain_drops_answer_line(self):
        out = "الخطوة الأولى.\nالإجابة النهائية: باسل"
        self.assertNotIn("باسل", split_chain(out))

    def test_step_coverage_bounds(self):
        q = BY_ID["logic-002"]
        self.assertGreaterEqual(step_coverage("تأخر القطار يستلزم فوات الاجتماع ونفي التالي", q["key_steps_ar"]), 0.0)
        self.assertLessEqual(step_coverage("نص لا علاقة له", q["key_steps_ar"]), 0.67)


class TestScoring(unittest.TestCase):
    def test_pass_requires_good_chain(self):
        q = BY_ID["logic-002"]
        pred = {"output": "نفي التالي يوجب نفي المقدم.\nالإجابة النهائية: لم يتأخر القطار عن موعده."}
        good = {"validity": 3, "coherence": 3, "sufficiency": 3, "chain_matches_answer": True}
        row = score_item(q, pred, good)
        self.assertTrue(row["answer_correct"])
        self.assertEqual(row["chain_score"], 1.0)
        self.assertTrue(row["passed"])

    def test_correct_but_broken_flagged(self):
        q = BY_ID["logic-002"]
        pred = {"output": "الإجابة النهائية: لم يتأخر القطار عن موعده."}
        weak = {"validity": 2, "coherence": 1, "sufficiency": 1, "chain_matches_answer": True}
        row = score_item(q, pred, weak)
        self.assertTrue(row["answer_correct"])
        self.assertFalse(row["passed"])
        self.assertTrue(row["correct_but_broken"])
        self.assertIn("E6", row["errors"])

    def test_wrong_answer_fails(self):
        q = BY_ID["logic-002"]
        pred = {"output": "الإجابة النهائية: تأخر القطار عن موعده."}
        good = {"validity": 3, "coherence": 3, "sufficiency": 3, "chain_matches_answer": True}
        row = score_item(q, pred, good)
        self.assertFalse(row["answer_correct"])
        self.assertFalse(row["passed"])

    def test_inconsistent_chain_fails(self):
        q = BY_ID["logic-002"]
        pred = {"output": "الإجابة النهائية: لم يتأخر القطار عن موعده."}
        inconsistent = {"validity": 3, "coherence": 3, "sufficiency": 3, "chain_matches_answer": False}
        row = score_item(q, pred, inconsistent)
        self.assertFalse(row["passed"])

    def test_summary_without_judge(self):
        q = BY_ID["logic-002"]
        row = score_item(q, {"output": "الإجابة النهائية: لم يتأخر القطار عن موعده."})
        s = summarize([row])
        self.assertIsNone(s["chain_score"])
        self.assertEqual(s["accuracy"], 1.0)


class TestJudgeParsing(unittest.TestCase):
    def test_parses_fenced_reply(self):
        txt = 'حسنًا:\n```json\n{"validity":3,"coherence":2,"sufficiency":3,"chain_matches_answer":true,"errors":["E2"],"justification":"ok"}\n```'
        obj = parse_judge_output(txt)
        self.assertEqual(obj["validity"], 3)
        self.assertEqual(obj["errors"], ["E2"])

    def test_rejects_missing_field(self):
        with self.assertRaises(ValueError):
            parse_judge_output('{"validity":3,"coherence":2}')

    def test_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            parse_judge_output('{"validity":7,"coherence":2,"sufficiency":3,"chain_matches_answer":true}')

    def test_prompt_contains_item_and_hides_nothing_needed(self):
        q = BY_ID["logic-009"]
        msgs = build_judge_messages(q, {"output": "سلسلة تجريبية"})
        text = msgs[1]["content"]
        self.assertIn(q["question_ar"], text)
        self.assertIn(q["reference_chain_ar"][0], text)
        self.assertIn("سلسلة تجريبية", text)
        self.assertIn("E6", msgs[0]["content"] + text)


class TestDataset(unittest.TestCase):
    def test_all_items_have_required_chain_material(self):
        for q in QUESTIONS:
            self.assertGreaterEqual(len(q["reference_chain_ar"]), 2, q["id"])
            self.assertGreaterEqual(len(q["key_steps_ar"]), 2, q["id"])
            self.assertLess(q["answer_index"], len(q["options_ar"]), q["id"])

    def test_ids_unique(self):
        self.assertEqual(len(BY_ID), len(QUESTIONS))

    def test_no_duplicate_question_text(self):
        texts = [q["question_ar"] for q in QUESTIONS]
        self.assertEqual(len(texts), len(set(texts)))


if __name__ == "__main__":
    unittest.main()
