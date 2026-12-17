"""The rubric judge: prompt construction, two backends, strict JSON parsing.

Backends:
  - StubJudge: reads recorded judge outputs from a JSONL fixture. Used by tests
    and by anyone who wants to run the pipeline offline with no API key.
  - APIJudge: any OpenAI-compatible chat-completions endpoint.

The judge is blind to which model produced the chain, and it always sees the
gold chain, so it grades the reasoning rather than matching an answer key.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

JUDGE_SYSTEM = """أنت مُقيِّم صارم لسلاسل الاستدلال في بنش مارك عربي.
مهمتك تقييم السلسلة نفسها، لا الإجابة فقط. إجابة صحيحة بسلسلة خاطئة ليست نجاحًا.

قواعد إلزامية:
1. قيّم كل بُعد من 0 إلى 3 حسب المراسي المعطاة، ولا تجامل.
2. اعتمد فقط على المعطيات الموجودة في السؤال. أي معلومة من خارج السؤال تُحسب خطأ من نوع E3.
3. افحص المصائد الشائعة المذكورة، وأضف رموز الأخطاء المناسبة.
4. لا تكتب أي شيء خارج كائن JSON واحد.

صيغة الإخراج، JSON فقط بلا أي نص قبله أو بعده:
{"validity":0,"coherence":0,"sufficiency":0,"final_matches":true,"chain_matches_answer":true,"errors":["E2"],"justification":"سطر واحد"}
"""

RUBRIC_ANCHORS = """مراسي الدرجات:

صحة الخطوات (validity):
3 = كل الخطوات صحيحة منطقيًا أو حسابيًا.
2 = خطأ واحد غير جوهري لا يغيّر النتيجة.
1 = خطأ جوهري مع بقاء جزء صحيح.
0 = معظم الخطوات خاطئة أو لا استدلال حقيقي.

الترابط (coherence):
3 = كل خطوة مبنية على ما قبلها بلا قفزات.
2 = قفزة واحدة صغيرة يمكن تتبعها.
1 = خطوات غير مترابطة أو استنتاجات بلا تبرير.
0 = خطوات مبعثرة أو تكرار للخاتمة.

الكفاية (sufficiency):
3 = تستخدم المعطيات اللازمة وتصل إلى النتيجة بلا زائد.
2 = تصل إلى النتيجة مع خطوة زائدة أو معطى مهمل.
1 = لا تصل إلى النتيجة أو تعتمد على معطى غير موجود.
0 = لا علاقة بين السلسلة والسؤال.

رموز الأخطاء: E1 خطأ حسابي، E2 استنتاج غير مبرر، E3 معطى غير موجود، E4 إهمال معطى،
E5 خطأ لغوي مؤثر، E6 إجابة صحيحة بسلسلة خاطئة، E7 توقف قبل النتيجة، E8 تجاهل استبعاد."""


def build_judge_messages(record: dict, prediction: dict) -> list[dict]:
    options = "\n".join(f"{i + 1}. {o}" for i, o in enumerate(record["options_ar"]))
    gold_chain = "\n".join(f"{i + 1}) {s}" for i, s in enumerate(record["reference_chain_ar"]))
    key_steps = "\n".join(f"- {s}" for s in record["key_steps_ar"])
    traps = "\n".join(f"- {s}" for s in record.get("common_traps_ar") or []) or "- (لا يوجد)"
    user = f"""السؤال:
{record['question_ar']}

الخيارات:
{options}

السلسلة المرجعية:
{gold_chain}

الخطوات المفتاحية التي يجب أن تظهر:
{key_steps}

المصائد الشائعة في هذا السؤال:
{traps}

سلسلة النموذج المطلوب تقييمها:
\"\"\"
{prediction.get('output', '')}
\"\"\"

{RUBRIC_ANCHORS}

أخرج JSON فقط."""
    return [
        {"role": "system", "content": JUDGE_SYSTEM},
        {"role": "user", "content": user},
    ]


REQUIRED_FIELDS = ("validity", "coherence", "sufficiency", "chain_matches_answer")


def parse_judge_output(text: str) -> dict:
    """Extract the JSON object from a judge reply and validate its fields."""
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError(f"judge reply has no JSON object: {text[:200]!r}")
    obj = json.loads(text[start:end + 1])
    missing = [f for f in REQUIRED_FIELDS if f not in obj]
    if missing:
        raise ValueError(f"judge reply missing fields {missing}")
    for f in ("validity", "coherence", "sufficiency"):
        v = int(obj[f])
        if not 0 <= v <= 3:
            raise ValueError(f"{f} out of range: {v}")
        obj[f] = v
    obj["chain_matches_answer"] = bool(obj["chain_matches_answer"])
    obj["errors"] = list(obj.get("errors") or [])
    return obj


class StubJudge:
    """Offline judge backed by a JSONL fixture of recorded judgments."""

    def __init__(self, fixtures_path: str):
        self.by_id: dict[tuple[str, int], dict] = {}
        with open(fixtures_path, encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                d = json.loads(line)
                self.by_id[(d["id"], d.get("run", 0))] = d

    def score(self, record: dict, prediction: dict) -> dict:
        key = (record["id"], prediction.get("run", 0))
        if key not in self.by_id:
            raise KeyError(f"no stub judgment for {key}")
        return parse_judge_output(json.dumps(self.by_id[key]))


class APIJudge:
    """OpenAI-compatible chat-completions judge."""

    def __init__(self, model: str, base_url: str, api_key_env: str, timeout: int = 120):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.api_key = os.environ.get(api_key_env, "")
        if not self.api_key:
            raise RuntimeError(f"environment variable {api_key_env} is not set")
        self.timeout = timeout

    def _call(self, messages: list[dict]) -> str:
        payload = json.dumps(
            {"model": self.model, "messages": messages, "temperature": 0, "max_tokens": 500}
        ).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=payload,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"},
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        return body["choices"][0]["message"]["content"]

    def score(self, record: dict, prediction: dict) -> dict:
        messages = build_judge_messages(record, prediction)
        last_err = None
        for _ in range(2):
            try:
                return parse_judge_output(self._call(messages))
            except (ValueError, KeyError, urllib.error.URLError) as e:  # retry once, then raise
                last_err = e
        raise RuntimeError(f"judge failed for {record['id']}: {last_err}")
