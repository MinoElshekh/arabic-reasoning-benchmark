"""Scoring: deterministic checks plus the rubric aggregate.

Deterministic (never delegated to a model):
  - answer_correct: extracted final answer equals the gold option
  - step_coverage: lexical coverage of key steps (weak signal, reported only)

From the judge (see docs/rubric.md):
  - validity, coherence, sufficiency (0-3 each) -> chain_score = (v+c+s)/9
  - chain_matches_answer, error codes
"""
from __future__ import annotations

from .normalize import extract_answer, split_chain, step_coverage

PASS_CHAIN_THRESHOLD = 0.67


def score_item(record: dict, prediction: dict, judge_result: dict | None = None) -> dict:
    options = record["options_ar"]
    output = prediction.get("output") or ""
    pred_index = extract_answer(output, options)

    row = {
        "id": record["id"],
        "domain": record.get("domain"),
        "subdomain": record.get("subdomain"),
        "difficulty": record.get("difficulty"),
        "model": prediction.get("model", "unknown"),
        "run": prediction.get("run", 0),
        "predicted_index": pred_index,
        "predicted_text": options[pred_index] if pred_index is not None else None,
        "gold_index": record["answer_index"],
        "answer_correct": pred_index == record["answer_index"],
        "step_coverage": round(step_coverage(split_chain(output), record["key_steps_ar"]), 3),
        "chain_score": None,
        "validity": None,
        "coherence": None,
        "sufficiency": None,
        "chain_matches_answer": None,
        "errors": [],
        "passed": None,
        "correct_but_broken": None,
        "judge_justification": None,
    }

    if judge_result is not None:
        v = int(judge_result["validity"])
        c = int(judge_result["coherence"])
        s = int(judge_result["sufficiency"])
        chain_score = round((v + c + s) / 9, 3)
        matches = bool(judge_result.get("chain_matches_answer"))
        passed = row["answer_correct"] and chain_score >= PASS_CHAIN_THRESHOLD and matches
        row.update(
            validity=v,
            coherence=c,
            sufficiency=s,
            chain_score=chain_score,
            chain_matches_answer=matches,
            errors=list(judge_result.get("errors") or []),
            judge_justification=judge_result.get("justification"),
            passed=passed,
            correct_but_broken=row["answer_correct"] and not passed,
        )
        if row["correct_but_broken"] and "E6" not in row["errors"]:
            row["errors"].append("E6")
    return row


def _mean(values):
    vals = [v for v in values if v is not None]
    return round(sum(vals) / len(vals), 3) if vals else None


def summarize(rows: list[dict]) -> dict:
    judged = [r for r in rows if r["chain_score"] is not None]
    summary = {
        "n": len(rows),
        "n_judged": len(judged),
        "accuracy": _mean([1.0 if r["answer_correct"] else 0.0 for r in rows]),
        "chain_score": _mean([r["chain_score"] for r in judged]),
        "validity": _mean([r["validity"] for r in judged]),
        "coherence": _mean([r["coherence"] for r in judged]),
        "sufficiency": _mean([r["sufficiency"] for r in judged]),
        "consistency": _mean([1.0 if r["chain_matches_answer"] else 0.0 for r in judged]),
        "pass_rate": _mean([1.0 if r["passed"] else 0.0 for r in judged]),
        "correct_but_broken": _mean([1.0 if r["correct_but_broken"] else 0.0 for r in judged]),
        "step_coverage": _mean([r["step_coverage"] for r in rows]),
        "answer_extraction_failed": sum(1 for r in rows if r["predicted_index"] is None),
    }
    return summary


def summarize_by(rows: list[dict], key: str) -> dict:
    buckets: dict[str, list[dict]] = {}
    for r in rows:
        buckets.setdefault(str(r.get(key)), []).append(r)
    return {k: summarize(v) for k, v in sorted(buckets.items())}


def summary_markdown(summary: dict, by_model: dict | None = None) -> str:
    def pct(v):
        return "—" if v is None else f"{v * 100:.1f}%"

    lines = [
        "# Results summary",
        "",
        "| metric | value |",
        "|---|---|",
        f"| questions | {summary['n']} |",
        f"| judged | {summary['n_judged']} |",
        f"| final-answer accuracy | {pct(summary['accuracy'])} |",
        f"| chain score (0-1) | {summary['chain_score']} |",
        f"| step validity (0-3) | {summary['validity']} |",
        f"| coherence (0-3) | {summary['coherence']} |",
        f"| sufficiency (0-3) | {summary['sufficiency']} |",
        f"| chain matches answer | {pct(summary['consistency'])} |",
        f"| passed (answer + chain) | {pct(summary['pass_rate'])} |",
        f"| correct but broken chain | {pct(summary['correct_but_broken'])} |",
        f"| key-step coverage (lexical) | {pct(summary['step_coverage'])} |",
        f"| answer extraction failed | {summary['answer_extraction_failed']} |",
    ]
    if by_model:
        lines += ["", "## By model", "", "| model | n | accuracy | chain score | passed |", "|---|---|---|---|---|"]
        for name, s in by_model.items():
            lines.append(f"| {name} | {s['n']} | {pct(s['accuracy'])} | {s['chain_score']} | {pct(s['pass_rate'])} |")
    return "\n".join(lines) + "\n"
