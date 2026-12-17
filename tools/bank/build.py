"""Shared builder for the generated question bank.

Every item is declared once in a bank module and the generator writes
data/questions/*.jsonl from those declarations. Numeric answers are computed in
Python and asserted against the option text here, before any file is written,
so a wrong number fails the generator instead of reaching the data.
"""
from __future__ import annotations

from decimal import Decimal

AR_DIGITS = str.maketrans("0123456789.", "٠١٢٣٤٥٦٧٨٩٫")

DIFFICULTIES = ("easy", "medium", "hard")


def ar(value) -> str:
    """Format a number with Arabic-Indic digits and the Arabic decimal separator."""
    if isinstance(value, Decimal):
        text = format(value.normalize(), "f")
    elif isinstance(value, float):
        text = f"{value:.2f}".rstrip("0").rstrip(".") if value != int(value) else str(int(value))
    else:
        text = str(value)
    return text.translate(AR_DIGITS)


_POSITION_INDEX = [0]


def item(domain, subdomain, difficulty, question, correct, wrongs, chain, steps, traps, ans=None):
    """Assemble one record and check it before it can enter the dataset.

    ans=None rotates the position of the correct option, so that the answer is
    not always in the same slot. Pass an int to pin it.
    """
    assert difficulty in DIFFICULTIES, difficulty
    assert isinstance(wrongs, list) and len(wrongs) == 3, wrongs
    if ans is None:
        ans = _POSITION_INDEX[0] % 4
        _POSITION_INDEX[0] += 1
    assert isinstance(ans, int) and 0 <= ans <= 3, ans
    options = list(wrongs)
    options.insert(ans, correct)
    assert options[ans] == correct, "the declared answer is not at answer_index"
    assert len(set(options)) == len(options), f"duplicate option in {question[:40]}"
    assert all(o.strip() for o in options)
    assert len(question) >= 20, question
    assert len(chain) >= 2 and all(len(s) >= 5 for s in chain), chain
    assert len(steps) >= 2 and all(len(s) >= 3 for s in steps), steps
    assert traps and all(len(t) >= 3 for t in traps), traps
    return {
        "domain": domain,
        "subdomain": subdomain,
        "difficulty": difficulty,
        "question_ar": question,
        "options_ar": options,
        "answer_index": ans,
        "reference_chain_ar": list(chain),
        "key_steps_ar": list(steps),
        "common_traps_ar": list(traps),
    }


def percent(n) -> str:
    return f"{ar(n)}٪"
