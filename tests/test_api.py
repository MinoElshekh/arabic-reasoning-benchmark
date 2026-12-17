"""Tests for the HTTP layer. Run: python3 -m unittest discover -s tests

These exercise the same deterministic checks as test_eval.py, through the API,
so a change that breaks the service is caught before it is deployed.
"""
from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

try:
    from fastapi.testclient import TestClient
except ImportError:  # pragma: no cover - API tests are skipped without fastapi
    TestClient = None

from api.app import app  # noqa: E402

GOOD_CHAIN = "نفي التالي يوجب نفي المقدم.\nالإجابة النهائية: لم يتأخر القطار عن موعده."


@unittest.skipIf(TestClient is None, "fastapi/httpx not installed")
class TestApi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_health(self):
        body = self.client.get("/health").json()
        self.assertEqual(body["status"], "ok")
        self.assertGreaterEqual(body["questions"], 25)

    def test_stats_cover_four_domains(self):
        body = self.client.get("/v1/stats").json()
        for domain in ("logic", "math", "science", "general_knowledge"):
            self.assertIn(domain, body["by_domain"])
            self.assertGreater(body["by_domain"][domain], 0)

    def test_questions_hide_the_answer_by_default(self):
        body = self.client.get("/v1/questions").json()
        first = body["questions"][0]
        for hidden in ("answer_index", "reference_chain_ar", "key_steps_ar", "common_traps_ar"):
            self.assertNotIn(hidden, first)
        self.assertIn("question_ar", first)

    def test_questions_can_include_gold(self):
        body = self.client.get("/v1/questions", params={"include_gold": "true"}).json()
        self.assertIn("answer_index", body["questions"][0])

    def test_domain_filter(self):
        body = self.client.get("/v1/questions", params={"domain": "math"}).json()
        expected = len(
            [line for line in (ROOT / "data/questions/math.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        )
        self.assertEqual(body["count"], expected)
        self.assertEqual(expected, 75)
        self.assertTrue(all(q["domain"] == "math" for q in body["questions"]))

    def test_unknown_question_is_404(self):
        self.assertEqual(self.client.get("/v1/questions/logic-999").status_code, 404)
        self.assertEqual(self.client.post("/v1/score", json={"id": "logic-999", "output": "x"}).status_code, 404)

    def test_score_correct_answer(self):
        body = self.client.post("/v1/score", json={"id": "logic-002", "output": GOOD_CHAIN}).json()
        self.assertTrue(body["answer_correct"])
        self.assertIsNone(body["chain_score"])
        self.assertIn("judge", body["note"])

    def test_score_wrong_answer(self):
        body = self.client.post(
            "/v1/score", json={"id": "logic-002", "output": "الإجابة النهائية: تأخر القطار عن موعده."}
        ).json()
        self.assertFalse(body["answer_correct"])

    def test_score_does_not_leak_the_gold_before_answering(self):
        # The response may reveal the gold text after scoring, but the request
        # must work without it and the extraction must be independent of it.
        body = self.client.post("/v1/score", json={"id": "math-001", "output": "الإجابة النهائية: ٣٩٦ جنيهًا"}).json()
        self.assertTrue(body["answer_correct"])
        self.assertEqual(body["gold_text"], "٣٩٦ جنيهًا")

    def test_evaluate_batch(self):
        body = self.client.post(
            "/v1/evaluate",
            json={
                "predictions": [
                    {"id": "logic-002", "output": GOOD_CHAIN, "model": "test"},
                    {"id": "math-001", "output": "الإجابة النهائية: ٤٠٨ جنيهات", "model": "test"},
                ],
                "include_rows": True,
            },
        ).json()
        self.assertEqual(body["scored"], 2)
        self.assertEqual(body["summary"]["n"], 2)
        self.assertEqual(body["summary"]["accuracy"], 0.5)
        self.assertEqual(len(body["rows"]), 2)

    def test_evaluate_rejects_unknown_ids(self):
        response = self.client.post("/v1/evaluate", json={"predictions": [{"id": "nope-001", "output": ""}]})
        self.assertEqual(response.status_code, 422)

    def test_validate_accepts_a_good_record_and_reports_a_bad_one(self):
        record = self.client.get("/v1/questions/math-001", params={"include_gold": "true"}).json()
        self.assertTrue(self.client.post("/v1/questions/validate", json=record).json()["valid"])
        broken = dict(record, answer_index=99)
        result = self.client.post("/v1/questions/validate", json=broken).json()
        self.assertFalse(result["valid"])
        self.assertTrue(result["errors"])

    def test_root_serves_the_demo_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])


if __name__ == "__main__":
    unittest.main()
