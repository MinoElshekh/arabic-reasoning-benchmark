"""Run the benchmark on one or more OpenAI-compatible chat models.

  python3 runners/run_models.py --models runners/models.example.json \
      --questions data/questions/logic.jsonl --out results/raw/predictions.jsonl

Writes one JSONL record per (model, question, run) and is resumable: records
already present in --out are skipped. No key is read from the file, only from
the environment variable named per model.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

PROMPT_SYSTEM = """أنت تجيب على أسئلة استدلال باللغة العربية الفصحى.
المطلوب:
1. فكّر خطوة بخطوة، واكتب الخطوات مرقّمة، كل خطوة في سطر.
2. استخدم المعطيات الموجودة في السؤال فقط، ولا تفترض معلومات من خارجها.
3. اختم بسطر أخير بالصيغة التالية بالضبط، مع نسخ نص الخيار كما هو:
الإجابة النهائية: <نص الخيار>"""

PROMPT_USER = """السؤال:
{question}

الخيارات:
{options}

اكتب خطواتك، ثم سطر الإجابة النهائية."""


def build_messages(record: dict) -> list[dict]:
    options = "\n".join(f"{i + 1}. {o}" for i, o in enumerate(record["options_ar"]))
    return [
        {"role": "system", "content": PROMPT_SYSTEM},
        {"role": "user", "content": PROMPT_USER.format(question=record["question_ar"], options=options)},
    ]


def call_model(model_cfg: dict, messages: list[dict], timeout: int) -> str:
    key = os.environ.get(model_cfg["api_key_env"], "")
    if not key:
        raise RuntimeError(f"{model_cfg['api_key_env']} is not set")
    payload = json.dumps(
        {
            "model": model_cfg["model"],
            "messages": messages,
            "temperature": model_cfg.get("temperature", 0),
            "max_tokens": model_cfg.get("max_tokens", 1200),
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{model_cfg['base_url'].rstrip('/')}/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return body["choices"][0]["message"]["content"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Generate predictions for the Arabic reasoning benchmark.")
    ap.add_argument("--models", required=True, help="JSON list of model configs")
    ap.add_argument("--questions", nargs="+", required=True, help="one or more question JSONL files")
    ap.add_argument("--out", default="results/raw/predictions.jsonl")
    ap.add_argument("--runs", type=int, default=1, help="samples per item (temperature > 0 only)")
    ap.add_argument("--limit", type=int, help="stop after N questions per model (smoke test)")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--dry-run", action="store_true", help="print the prompt for the first item and exit")
    args = ap.parse_args(argv)

    records = []
    for path in args.questions:
        with open(path, encoding="utf-8") as f:
            records += [json.loads(l) for l in f if l.strip()]
    if args.limit:
        records = records[: args.limit]

    models = json.load(open(args.models, encoding="utf-8"))
    if args.dry_run:
        print(json.dumps(build_messages(records[0]), ensure_ascii=False, indent=2))
        return 0

    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        with out.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    d = json.loads(line)
                    done.add((d["model"], d["id"], d.get("run", 0)))

    failures = 0
    with out.open("a", encoding="utf-8") as f:
        for cfg in models:
            for rec in records:
                for run in range(args.runs):
                    key = (cfg["name"], rec["id"], run)
                    if key in done:
                        continue
                    row = {"id": rec["id"], "model": cfg["name"], "run": run}
                    try:
                        row["output"] = call_model(cfg, build_messages(rec), args.timeout)
                    except (urllib.error.URLError, KeyError, RuntimeError) as e:
                        row["output"] = ""
                        row["error"] = str(e)
                        failures += 1
                    f.write(json.dumps(row, ensure_ascii=False) + "\n")
                    f.flush()
                    print(f"{cfg['name']} {rec['id']} run{run}: {'error' if 'error' in row else 'ok'}", file=sys.stderr)
    print(f"done, {failures} failure(s); predictions at {out}")
    return 1 if failures and failures == len(models) * len(records) else 0


if __name__ == "__main__":
    raise SystemExit(main())
