"""Inter-judge agreement: the number the rubric says must be published.

The protocol (docs/rubric.md) requires two independent judges and a published
agreement figure. This module computes it from two scored files.

  python3 -m eval.agreement results/scored.judgeA.jsonl results/scored.judgeB.jsonl

Reports:
  - Cohen's kappa on the pass/fail decision
  - exact agreement rate on pass/fail
  - mean absolute difference per dimension
  - share of items where any dimension differs by more than 1 point
    (those items are the ones that go to the third judge or to manual review)
"""
from __future__ import annotations

import json
import sys


def cohen_kappa(labels_a: list, labels_b: list) -> float | None:
    """Cohen's kappa for two raters over the same items, binary or nominal labels."""
    n = len(labels_a)
    if n == 0 or n != len(labels_b):
        return None
    observed = sum(1 for a, b in zip(labels_a, labels_b) if a == b) / n
    values = sorted({*labels_a, *labels_b}, key=str)
    expected = 0.0
    for v in values:
        pa = sum(1 for a in labels_a if a == v) / n
        pb = sum(1 for b in labels_b if b == v) / n
        expected += pa * pb
    if expected == 1.0:
        return 1.0 if observed == 1.0 else None
    return round((observed - expected) / (1 - expected), 3)


def _by_id(path: str) -> dict[tuple[str, int], dict]:
    out = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                d = json.loads(line)
                out[(d["id"], d.get("run", 0))] = d
    return out


def agreement_report(path_a: str, path_b: str) -> dict:
    a, b = _by_id(path_a), _by_id(path_b)
    shared = sorted(set(a) & set(b))
    if not shared:
        raise SystemExit("the two files share no items")

    pass_a = [bool(a[k]["passed"]) for k in shared]
    pass_b = [bool(b[k]["passed"]) for k in shared]
    exact = sum(1 for x, y in zip(pass_a, pass_b) if x == y) / len(shared)

    dims = {}
    for dim in ("validity", "coherence", "sufficiency"):
        diffs = [abs(int(a[k][dim]) - int(b[k][dim])) for k in shared if a[k][dim] is not None and b[k][dim] is not None]
        dims[dim] = {
            "mean_abs_diff": round(sum(diffs) / len(diffs), 3) if diffs else None,
            "n": len(diffs),
        }

    big = [
        k for k in shared
        if any(
            a[k][d] is not None and b[k][d] is not None and abs(int(a[k][d]) - int(b[k][d])) > 1
            for d in ("validity", "coherence", "sufficiency")
        )
    ]

    return {
        "n_items": len(shared),
        "pass_agreement": round(exact, 3),
        "pass_kappa": cohen_kappa(pass_a, pass_b),
        "dimensions": dims,
        "items_needing_third_judge": [k[0] for k in big],
    }


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    report = agreement_report(argv[1], argv[2])
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
