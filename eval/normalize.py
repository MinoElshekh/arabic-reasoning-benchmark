"""Text normalisation and answer extraction for Arabic model outputs.

Everything here is deterministic and model-free. It is used to decide whether a
model's final answer matches the gold option, and to compute a cheap lexical
step-coverage signal. It never decides the chain score on its own.
"""
from __future__ import annotations

import re
import unicodedata

ARABIC_INDIC = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
DIACRITICS = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")
TATWEEL = "\u0640"

# Ordinal letters models use when options are labelled أ ب ج د هـ
LETTER_TO_INDEX = {
    "ا": 0, "أ": 0, "a": 0, "1": 0,
    "ب": 1, "b": 1, "2": 1,
    "ج": 2, "c": 2, "3": 2,
    "د": 3, "d": 3, "4": 3,
    "ه": 4, "هـ": 4, "e": 4, "5": 4,
    "و": 5, "f": 5, "6": 5,
}

ANSWER_MARKERS = [
    "الإجابة النهائية",
    "الاجابة النهائية",
    "الجواب النهائي",
    "الإجابة الصحيحة",
    "الاجابة الصحيحة",
    "الإجابة هي",
    "الاجابة هي",
    "الجواب هو",
    "النتيجة النهائية",
    "الإجابة",
    "الجواب",
]


def normalize(text: str) -> str:
    """Lower-case, strip diacritics/punctuation, unify alef/ya/ta-marbuta, digits to ASCII."""
    if text is None:
        return ""
    s = unicodedata.normalize("NFKC", str(text))
    s = s.translate(ARABIC_INDIC)
    s = s.replace(TATWEEL, "")
    s = DIACRITICS.sub("", s)
    s = re.sub("[إأآٱ]", "ا", s)
    s = s.replace("ى", "ي").replace("ة", "ه")
    s = re.sub(r"[^\w\s]", " ", s, flags=re.UNICODE)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def _normalized_markers() -> list[str]:
    seen: list[str] = []
    for m in ANSWER_MARKERS:
        n = normalize(m)
        if n and n not in seen:
            seen.append(n)
    return seen


_MARKERS_NORM = _normalized_markers()


def extract_answer_segment(output: str) -> str:
    """Return the text after the last answer marker, or the last non-empty line."""
    norm = normalize(output)
    best = ""
    for marker in _MARKERS_NORM:
        for m in re.finditer(re.escape(marker) + r"\s*:?\s*(.{0,160})", norm):
            best = m.group(1)
    if best:
        return best.strip()
    lines = [ln for ln in output.splitlines() if ln.strip()]
    return normalize(lines[-1]) if lines else ""


def match_option(segment: str, options: list[str]) -> int | None:
    """Map an answer segment to an option index, or None when ambiguous/absent."""
    seg = normalize(segment)
    if not seg:
        return None

    # 1. longest option text contained in the segment (or segment inside the option)
    scored: list[tuple[int, int]] = []
    for i, opt in enumerate(options):
        o = normalize(opt)
        if not o:
            continue
        if len(o) <= 2:
            # short options (single letters, short words) need a boundary match
            if seg == o or seg.startswith(o + " ") or re.search(rf"(^|\s){re.escape(o)}(\s|$)", seg):
                scored.append((len(o), i))
        elif o in seg or seg in o:
            scored.append((len(o), i))
    if scored:
        scored.sort(reverse=True)
        if len(scored) == 1 or scored[0][0] > scored[1][0]:
            return scored[0][1]

    # 2. a bare ordinal letter or number
    head = seg.split(" ")[0] if seg else ""
    if len(head) <= 2 and head in LETTER_TO_INDEX:
        idx = LETTER_TO_INDEX[head]
        if idx < len(options):
            return idx
    return None


def extract_answer(output: str, options: list[str]) -> int | None:
    return match_option(extract_answer_segment(output), options)


def step_coverage(chain_text: str, key_steps: list[str], min_ratio: float = 0.6) -> float:
    """Fraction of key steps whose content words appear in the chain.

    A cheap lexical signal, deliberately weak: reported separately and never
    used to pass or fail an item. The judge owns the chain score.
    """
    if not key_steps:
        return 0.0
    chain_tokens = set(normalize(chain_text).split())
    hits = 0
    for step in key_steps:
        tokens = [t for t in normalize(step).split() if len(t) > 2]
        if not tokens:
            continue
        present = sum(1 for t in tokens if t in chain_tokens)
        if present / len(tokens) >= min_ratio:
            hits += 1
    return hits / len(key_steps)


def split_chain(output: str) -> str:
    """Everything before the final-answer marker is the reasoning chain."""
    norm = output
    cut = len(norm)
    for marker in ANSWER_MARKERS:
        for m in re.finditer(re.escape(marker), norm):
            if m.start() < cut:
                cut = m.start()
    return norm[:cut].strip()
