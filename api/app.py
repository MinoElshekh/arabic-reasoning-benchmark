"""HTTP API over the Arabic Reasoning Chain Benchmark.

It serves the question set, scores a model's reasoning output with the same
deterministic checks the evaluation harness uses (eval/normalize.py and
eval/score.py), and validates candidate question records against the schema.

What it does not do: the rubric chain score. That needs a judge model and an
API key, so it stays in eval/run_eval.py --judge api. POST /v1/score returns the
deterministic half (final-answer match and lexical step coverage) and says so in
the response, rather than returning a number it cannot compute.

Run it:
    uvicorn api.app:app --port 8000          # from the repo root
    docker build -t arabic-reasoning-benchmark . && docker run -p 8000:8000 arabic-reasoning-benchmark
"""
from __future__ import annotations

import json
import pathlib
import sys
from typing import Any, Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from eval.normalize import extract_answer, split_chain, step_coverage  # noqa: E402
from eval.score import score_item, summarize  # noqa: E402

QUESTIONS_DIR = ROOT / "data" / "questions"
SCHEMA_PATH = ROOT / "data" / "schema" / "question.schema.json"

# Fields a visitor must not see before answering: the gold answer, the reference
# chain, the key steps and the traps the item is designed to catch.
GOLD_FIELDS = ("answer_index", "reference_chain_ar", "key_steps_ar", "common_traps_ar")
MAX_PREDICTIONS = 500
VERSION = "0.2.0"


def load_questions() -> tuple[list[dict], dict[str, str]]:
    """Read every data/questions/*.jsonl file. Returns records and id -> file."""
    records: list[dict] = []
    where: dict[str, str] = {}
    for path in sorted(QUESTIONS_DIR.glob("*.jsonl")):
        with path.open(encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                record = json.loads(line)
                records.append(record)
                where[record["id"]] = f"{path.name}:{lineno}"
    return records, where


QUESTIONS, QUESTION_LOCATION = load_questions()
BY_ID = {q["id"]: q for q in QUESTIONS}


def public(record: dict, include_gold: bool) -> dict:
    if include_gold:
        return record
    return {k: v for k, v in record.items() if k not in GOLD_FIELDS}


class ScoreRequest(BaseModel):
    id: str = Field(description="Question id, for example logic-002")
    output: str = Field(default="", description="The model's full answer, chain included")
    model: str = Field(default="visitor", description="Label recorded on the result")


class Prediction(BaseModel):
    id: str
    output: str = ""
    model: str = "visitor"
    run: int = 0


class EvaluateRequest(BaseModel):
    predictions: list[Prediction] = Field(min_length=1, max_length=MAX_PREDICTIONS)
    include_rows: bool = Field(default=False, description="Also return per-item rows")


app = FastAPI(
    title="Arabic Reasoning Chain Benchmark API",
    version=VERSION,
    summary="Serve the question set and score model reasoning chains.",
    description=(
        "The deterministic half of the benchmark as an HTTP service: browse the items, "
        "score one model output, or score a batch and get the summary table. "
        "The rubric chain score needs a judge model; run `python -m eval.run_eval --judge api`."
    ),
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health", tags=["meta"], summary="Liveness and dataset size")
def health() -> dict[str, Any]:
    return {"status": "ok", "version": VERSION, "questions": len(QUESTIONS)}


@app.get("/v1/stats", tags=["meta"], summary="Counts by domain, difficulty and review status")
def stats() -> dict[str, Any]:
    def count(key: str) -> dict[str, int]:
        out: dict[str, int] = {}
        for record in QUESTIONS:
            value = record.get(key)
            if isinstance(value, dict):
                value = value.get("status")
            out[str(value)] = out.get(str(value), 0) + 1
        return dict(sorted(out.items()))

    return {
        "version": VERSION,
        "questions": len(QUESTIONS),
        "by_domain": count("domain"),
        "by_difficulty": count("difficulty"),
        "by_review_status": count("review"),
        "files": sorted({loc.split(":")[0] for loc in QUESTION_LOCATION.values()}),
    }


@app.get("/v1/schema", tags=["meta"], summary="The question JSON Schema")
def schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


@app.get("/v1/questions", tags=["questions"], summary="List questions")
def list_questions(
    domain: str | None = Query(default=None, description="logic, math, science or general_knowledge"),
    difficulty: Literal["easy", "medium", "hard"] | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    include_gold: bool = Query(default=False, description="Include answer, reference chain, steps and traps"),
) -> dict[str, Any]:
    rows = QUESTIONS
    if domain:
        rows = [r for r in rows if r["domain"] == domain]
    if difficulty:
        rows = [r for r in rows if r["difficulty"] == difficulty]
    window = rows[offset : offset + limit]
    return {
        "count": len(rows),
        "returned": len(window),
        "offset": offset,
        "include_gold": include_gold,
        "questions": [public(r, include_gold) for r in window],
    }


@app.get("/v1/questions/{question_id}", tags=["questions"], summary="One question")
def get_question(
    question_id: str,
    include_gold: bool = Query(default=False),
) -> dict[str, Any]:
    record = BY_ID.get(question_id)
    if record is None:
        raise HTTPException(status_code=404, detail=f"unknown question id {question_id!r}")
    return public(record, include_gold)


@app.post("/v1/score", tags=["scoring"], summary="Score one model output")
def score(request: ScoreRequest) -> dict[str, Any]:
    record = BY_ID.get(request.id)
    if record is None:
        raise HTTPException(status_code=404, detail=f"unknown question id {request.id!r}")

    prediction = {"id": request.id, "output": request.output, "model": request.model, "run": 0}
    row = score_item(record, prediction)
    options = record["options_ar"]
    return {
        "id": row["id"],
        "model": row["model"],
        "domain": row["domain"],
        "difficulty": row["difficulty"],
        "answer_correct": row["answer_correct"],
        "predicted_index": row["predicted_index"],
        "predicted_text": row["predicted_text"],
        "gold_text": options[record["answer_index"]],
        "step_coverage": row["step_coverage"],
        "chain_score": None,
        "note": (
            "chain_score, validity, coherence and sufficiency need a judge model: "
            "python -m eval.run_eval --judge api with an API key. This endpoint returns the "
            "deterministic checks only."
        ),
        "diagnostics": {
            "extracted_answer_segment": _answer_segment(request.output),
            "chain_characters": len(split_chain(request.output)),
            "options": len(options),
        },
    }


@app.post("/v1/evaluate", tags=["scoring"], summary="Score a batch and get the summary")
def evaluate(request: EvaluateRequest) -> dict[str, Any]:
    rows: list[dict] = []
    unknown: list[str] = []
    for prediction in request.predictions:
        record = BY_ID.get(prediction.id)
        if record is None:
            unknown.append(prediction.id)
            continue
        rows.append(score_item(record, prediction.model_dump()))
    if not rows:
        raise HTTPException(status_code=422, detail=f"no known question ids; unknown: {sorted(set(unknown))[:10]}")
    body: dict[str, Any] = {
        "scored": len(rows),
        "unknown_ids": sorted(set(unknown)),
        "summary": summarize(rows),
        "note": "chain_score and pass_rate stay null without a judge model.",
    }
    if request.include_rows:
        body["rows"] = rows
    return body


def _answer_segment(output: str) -> str:
    """The text the extractor read the answer from, for debugging a wrong score."""
    from eval.normalize import extract_answer_segment

    return extract_answer_segment(output)[:200]


@app.post("/v1/questions/validate", tags=["questions"], summary="Validate a candidate question record")
def validate_record(record: dict[str, Any]) -> dict[str, Any]:
    try:
        import jsonschema
    except ImportError:  # pragma: no cover - schema check is optional
        raise HTTPException(status_code=503, detail="jsonschema is not installed in this deployment")
    schema_doc = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema_doc)
    errors = [
        {"path": "/".join(str(p) for p in error.absolute_path), "message": error.message}
        for error in sorted(validator.iter_errors(record), key=lambda e: list(map(str, e.absolute_path)))
    ]
    return {"valid": not errors, "errors": errors}


# The demo page and the data it reads, served from the same image so that
# `docker run -p 8000:8000` gives a working site with a live API behind it.
app.mount("/data", StaticFiles(directory=ROOT / "data"), name="data")
if (ROOT / "docs").is_dir():
    app.mount("/docs", StaticFiles(directory=ROOT / "docs"), name="docs")
if (ROOT / "site").is_dir():
    app.mount("/site", StaticFiles(directory=ROOT / "site"), name="site")


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    page = ROOT / "index.html"
    if not page.is_file():
        raise HTTPException(status_code=404, detail="index.html is missing from the image")
    return FileResponse(page, media_type="text/html")
