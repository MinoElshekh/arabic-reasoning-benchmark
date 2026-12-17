# results/

- `raw/predictions.example.jsonl`: ten synthetic predictions, written by hand to exercise the harness. Not model output.
- `scored.example.jsonl`, `summary.example.md`: what the harness produced from them with the offline stub judge.

Real runs go in `raw/predictions.<model>.jsonl` and are ignored by git unless you choose to commit them.
No model result is published until the judge agreement number (Cohen's kappa) and the 10 percent manual review sample are in place, per docs/rubric.md.
