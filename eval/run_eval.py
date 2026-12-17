"""Score a predictions file against the question set.

Usage (from the repo root):
  python3 -m eval.run_eval \
      --questions data/questions/logic.jsonl \
      --predictions results/raw/predictions.jsonl \
      --judge none|stub|api \
      --out results/scored.jsonl --summary results/summary.md

With --judge none only the deterministic checks run (answer correctness and
key-step coverage); chain_score and pass_rate stay null. That mode is for a
quick smoke test, not for reported results.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

from .judge import APIJudge, StubJudge
from .score import score_item, summarize, summarize_by, summary_markdown


def load_jsonl(path: str) -> list[dict]:
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def make_judge(args):
    if args.judge == "none":
        return None
    if args.judge == "stub":
        if not args.stub_fixtures:
            sys.exit("--judge stub needs --stub-fixtures")
        return StubJudge(args.stub_fixtures)
    return APIJudge(args.judge_model, args.judge_base_url, args.judge_api_key_env)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Score model reasoning chains on the Arabic benchmark.")
    ap.add_argument("--questions", required=True, help="JSONL question file")
    ap.add_argument("--predictions", required=True, help="JSONL predictions: {id, model, output, run?}")
    ap.add_argument("--judge", default="none", choices=["none", "stub", "api"])
    ap.add_argument("--stub-fixtures", help="JSONL of recorded judge outputs (for --judge stub)")
    ap.add_argument("--judge-model", default="gpt-4.1", help="judge model name for --judge api")
    ap.add_argument("--judge-base-url", default="https://api.openai.com/v1")
    ap.add_argument("--judge-api-key-env", default="OPENAI_API_KEY")
    ap.add_argument("--out", default="results/scored.jsonl")
    ap.add_argument("--summary", default="results/summary.md")
    args = ap.parse_args(argv)

    questions = {q["id"]: q for q in load_jsonl(args.questions)}
    predictions = load_jsonl(args.predictions)
    judge = make_judge(args)

    scored: list[dict] = []
    for pred in predictions:
        rec = questions.get(pred.get("id"))
        if rec is None:
            print(f"skip: prediction for unknown id {pred.get('id')!r}", file=sys.stderr)
            continue
        judge_result = judge.score(rec, pred) if judge else None
        scored.append(score_item(rec, pred, judge_result))

    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for row in scored:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    overall = summarize(scored)
    by_model = summarize_by(scored, "model") if len({r["model"] for r in scored}) > 1 else None
    pathlib.Path(args.summary).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(args.summary).write_text(summary_markdown(overall, by_model), encoding="utf-8")

    print(json.dumps(overall, ensure_ascii=False, indent=2))
    print(f"\nwrote {out} and {args.summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
