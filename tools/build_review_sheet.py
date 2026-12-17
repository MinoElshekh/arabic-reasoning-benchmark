"""Build a review sheet Mino can work through in one sitting.

Each sheet holds one batch of 25 questions. Opening a question shows its
reference chain, the key steps and the traps it was written to catch; marking it
اعتماد is what makes it a reviewed item in her name once the exported decisions
are applied with tools/apply_review.py.

  python3 tools/build_review_sheet.py --batch 1
  python3 tools/build_review_sheet.py --batch 1 --out review/batch-01.html
"""
from __future__ import annotations

import argparse
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from review_lib import BATCH_SIZE, batch_slice, load_all, ordered_for_review  # noqa: E402

DOMAIN_LABEL = {
    "logic": "منطق",
    "math": "رياضيات",
    "science": "علوم",
    "general_knowledge": "ثقافة عامة",
}
DIFFICULTY_LABEL = {"easy": "سهل", "medium": "متوسط", "hard": "صعب"}
AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def ar(n) -> str:
    return str(n).translate(AR_DIGITS)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_item(record: dict) -> str:
    options = []
    for index, option in enumerate(record["options_ar"]):
        correct = index == record["answer_index"]
        cls = "option correct" if correct else "option"
        mark = '<span class="mark">الإجابة المرجعية</span>' if correct else ""
        options.append(f'<li class="{cls}"><span class="letter">{esc(ar(index + 1))}</span><span class="text">{esc(option)}</span>{mark}</li>')
    chain = "".join(f"<li>{esc(step)}</li>" for step in record["reference_chain_ar"])
    steps = "".join(f"<li>{esc(step)}</li>" for step in record["key_steps_ar"])
    traps = "".join(f"<li>{esc(trap)}</li>" for trap in record["common_traps_ar"])
    return f"""
    <article class="card" data-id="{esc(record['id'])}">
      <header class="card-head">
        <span class="qid">{esc(record['id'])}</span>
        <span class="tag">{esc(DOMAIN_LABEL.get(record['domain'], record['domain']))}</span>
        <span class="tag muted">{esc(record['subdomain'])}</span>
        <span class="tag diff {esc(record['difficulty'])}">{esc(DIFFICULTY_LABEL.get(record['difficulty'], record['difficulty']))}</span>
        <span class="state" data-role="state"></span>
      </header>
      <p class="question">{esc(record['question_ar'])}</p>
      <ol class="options">{''.join(options)}</ol>
      <details>
        <summary>السلسلة المرجعية والخطوات والمصائد</summary>
        <div class="detail">
          <h4>السلسلة المرجعية</h4>
          <ol class="chain">{chain}</ol>
          <h4>الخطوات المفتاحية</h4>
          <ul>{steps}</ul>
          <h4>المصائد التي كُتب السؤال ليكشفها</h4>
          <ul>{traps}</ul>
        </div>
      </details>
      <div class="actions">
        <button type="button" data-status="reviewed" class="btn approve">اعتماد</button>
        <button type="button" data-status="needs_edit" class="btn edit">يحتاج تعديلًا</button>
        <button type="button" data-status="rejected" class="btn reject">رفض</button>
        <input class="note" type="text" placeholder="ملاحظة (تلزم عند الرفض)" aria-label="ملاحظة على السؤال">
      </div>
    </article>"""


TEMPLATE = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ورقة مراجعة — الدفعة {batch_ar} · البنش مارك العربي للاستدلال</title>
<style>
  :root {{
    --ink: #0f1b33;
    --ink-soft: #47536b;
    --gold: #c9a227;
    --line: #e2e6ee;
    --bg: #f7f8fb;
    --green: #1f7a4d;
    --red: #a83232;
    --amber: #9a6b00;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--bg); color: var(--ink);
    font-family: "Segoe UI", "Noto Naskh Arabic", "Traditional Arabic", system-ui, sans-serif;
    line-height: 1.75; font-size: 17px;
  }}
  .wrap {{ max-width: 860px; margin: 0 auto; padding: 20px 16px 64px; }}
  header.top {{
    background: var(--ink); color: #fff; padding: 22px 16px 18px; margin-bottom: 18px;
  }}
  header.top .inner {{ max-width: 860px; margin: 0 auto; }}
  header.top h1 {{ margin: 0 0 6px; font-size: 22px; font-weight: 700; }}
  header.top p {{ margin: 0; color: #c8d0e0; font-size: 15px; }}
  .bar {{
    position: sticky; top: 0; z-index: 5; background: #fff; border-bottom: 1px solid var(--line);
    padding: 10px 16px; display: flex; flex-wrap: wrap; gap: 10px; align-items: center;
  }}
  .bar .inner {{ max-width: 860px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 10px; align-items: center; width: 100%; }}
  .counter {{ font-weight: 700; font-size: 15px; }}
  .counter span {{ color: var(--ink-soft); font-weight: 400; }}
  .spacer {{ flex: 1 1 auto; }}
  .name {{ display: flex; align-items: center; gap: 6px; font-size: 14px; color: var(--ink-soft); }}
  .name input {{ width: 120px; padding: 6px 8px; border: 1px solid var(--line); border-radius: 8px; font: inherit; }}
  button.export {{
    background: var(--gold); color: #1b1400; border: 0; border-radius: 10px;
    padding: 9px 16px; font: inherit; font-weight: 700; cursor: pointer;
  }}
  .card {{
    background: #fff; border: 1px solid var(--line); border-radius: 14px;
    padding: 16px 18px 14px; margin: 0 0 14px;
  }}
  .card[data-state="reviewed"] {{ border-color: #b7dcc7; box-shadow: 0 0 0 2px #e4f3ea inset; }}
  .card[data-state="rejected"] {{ border-color: #e8c3c3; box-shadow: 0 0 0 2px #f9ecec inset; }}
  .card[data-state="needs_edit"] {{ border-color: #ecdcae; box-shadow: 0 0 0 2px #fbf4e2 inset; }}
  .card-head {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 8px; }}
  .qid {{ font-family: ui-monospace, "SFMono-Regular", Menlo, monospace; font-size: 13px; color: var(--ink-soft); direction: ltr; }}
  .tag {{ font-size: 12.5px; background: #eef1f7; color: var(--ink-soft); border-radius: 999px; padding: 2px 10px; }}
  .tag.muted {{ background: transparent; border: 1px solid var(--line); direction: ltr; }}
  .tag.diff.easy {{ background: #e8f3ec; color: var(--green); }}
  .tag.diff.medium {{ background: #f6f0dc; color: var(--amber); }}
  .tag.diff.hard {{ background: #f6e7e7; color: var(--red); }}
  .state {{ margin-inline-start: auto; font-size: 13px; font-weight: 700; }}
  .state.reviewed {{ color: var(--green); }}
  .state.rejected {{ color: var(--red); }}
  .state.needs_edit {{ color: var(--amber); }}
  .question {{ margin: 4px 0 12px; font-size: 18px; }}
  ol.options {{ list-style: none; margin: 0 0 10px; padding: 0; }}
  .option {{ display: flex; gap: 10px; align-items: flex-start; padding: 7px 10px; border-radius: 10px; }}
  .option + .option {{ margin-top: 4px; }}
  .option.correct {{ background: #eef7f1; border: 1px solid #cfe8d8; }}
  .letter {{
    flex: 0 0 22px; height: 22px; border-radius: 50%; background: #eef1f7; color: var(--ink-soft);
    display: inline-flex; align-items: center; justify-content: center; font-size: 13px; margin-top: 3px;
  }}
  .option.correct .letter {{ background: var(--green); color: #fff; }}
  .mark {{ margin-inline-start: auto; font-size: 12px; color: var(--green); white-space: nowrap; }}
  details {{ border-top: 1px dashed var(--line); padding-top: 8px; }}
  summary {{ cursor: pointer; font-size: 14.5px; color: var(--ink-soft); }}
  .detail h4 {{ margin: 12px 0 4px; font-size: 14px; color: var(--ink-soft); font-weight: 700; }}
  .detail ol, .detail ul {{ margin: 0; padding-inline-start: 22px; font-size: 15.5px; }}
  .detail li + li {{ margin-top: 4px; }}
  .actions {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }}
  .btn {{
    font: inherit; font-size: 15px; border-radius: 10px; padding: 7px 14px; cursor: pointer;
    border: 1px solid var(--line); background: #fff; color: var(--ink);
  }}
  .btn.approve[aria-pressed="true"] {{ background: var(--green); border-color: var(--green); color: #fff; }}
  .btn.edit[aria-pressed="true"] {{ background: var(--amber); border-color: var(--amber); color: #fff; }}
  .btn.reject[aria-pressed="true"] {{ background: var(--red); border-color: var(--red); color: #fff; }}
  .note {{ flex: 1 1 200px; min-width: 160px; padding: 7px 10px; border: 1px solid var(--line); border-radius: 10px; font: inherit; font-size: 15px; }}
  .foot {{ background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 16px 18px; margin-top: 20px; }}
  .foot h2 {{ margin: 0 0 8px; font-size: 17px; }}
  .foot ol {{ margin: 0; padding-inline-start: 22px; font-size: 15.5px; }}
  .out {{ width: 100%; min-height: 120px; margin-top: 10px; font-family: ui-monospace, Menlo, monospace; font-size: 12.5px; direction: ltr; }}
  .toast {{ position: fixed; inset-inline: 0; bottom: 16px; text-align: center; font-size: 14px; color: var(--green); }}
  @media print {{ .bar, .actions, .foot .out, button.export {{ display: none; }} }}
</style>
</head>
<body>
<header class="top">
  <div class="inner">
    <h1>ورقة مراجعة الأسئلة — الدفعة {batch_ar} من {total_batches_ar}</h1>
    <p>الأسئلة مكتوبة بمساعدة نموذج لغوي. اعتمادك للسؤال هو ما يجعله «مراجَعًا» باسمك، ولا يُسجَّل ذلك قبل أن تختاري.</p>
  </div>
</header>

<div class="bar">
  <div class="inner">
    <div class="counter" id="counter">٠ من {count_ar}</div>
    <div class="spacer"></div>
    <label class="name">اسمك <input id="reviewer" value="Mino" aria-label="اسم المراجع"></label>
    <button type="button" class="export" id="export">نسخ القرارات</button>
  </div>
</div>

<div class="wrap">
  <div id="items">
{cards}
  </div>

  <section class="foot">
    <h2>ما بعد المراجعة</h2>
    <ol>
      <li>اضغطي «نسخ القرارات» ثم ألصقي النص الذي يظهر في المحادثة، أو نزّلي الملف وأرسليه.</li>
      <li>يُطبَّق الملف على قاعدة الأسئلة باسمك وتاريخ اليوم: كل سؤال اعتمدتِه يصبح <code>review.status = "reviewed"</code> مع اسمك.</li>
      <li>ما تختارين له «يحتاج تعديلًا» يبقى مسودة مع ملاحظتك، ويُعاد إليك بعد التعديل. والرفض يُسجَّل مع سببه لأن معدل الرفض رقم يُنشر.</li>
    </ol>
    <p class="hint" style="font-size:14px;color:#47536b">لا يُغيَّر شيء قبل أن تُطبَّق قراراتك. وإذا أغلقتِ الصفحة، تبقى اختياراتك محفوظة على هذا الجهاز.</p>
    <textarea class="out" id="out" readonly aria-label="القرارات بصيغة JSON"></textarea>
    <p class="toast" id="toast" hidden>تم نسخ القرارات</p>
  </section>
</div>

<script>
const BATCH = {batch};
const ITEMS = {items_json};
const STORE_KEY = "arb-review-batch-" + BATCH;
const state = JSON.parse(localStorage.getItem(STORE_KEY) || "{{}}");
const labels = {{reviewed: "معتمد", rejected: "مرفوض", needs_edit: "يحتاج تعديلًا"}};

function save() {{ localStorage.setItem(STORE_KEY, JSON.stringify(state)); }}

function refresh() {{
  let done = 0, approved = 0, rejected = 0, edit = 0;
  document.querySelectorAll(".card").forEach(card => {{
    const id = card.dataset.id;
    const entry = state[id];
    const stateEl = card.querySelector('[data-role="state"]');
    if (entry) {{
      done++;
      card.dataset.state = entry.status;
      stateEl.textContent = labels[entry.status] || "";
      stateEl.className = "state " + entry.status;
      const noteEl = card.querySelector(".note");
      if (document.activeElement !== noteEl) noteEl.value = entry.note || "";
      if (entry.status === "reviewed") approved++;
      if (entry.status === "rejected") rejected++;
      if (entry.status === "needs_edit") edit++;
    }} else {{
      card.removeAttribute("data-state");
      stateEl.textContent = "";
      stateEl.className = "state";
    }}
    card.querySelectorAll("[data-status]").forEach(btn => {{
      btn.setAttribute("aria-pressed", entry && entry.status === btn.dataset.status ? "true" : "false");
    }});
  }});
  const ar = n => String(n).replace(/[0-9]/g, d => "٠١٢٣٤٥٦٧٨٩"[d]);
  document.getElementById("counter").innerHTML =
    ar(done) + " من " + ar(ITEMS.length) + " <span>· معتمد " + ar(approved) + " · مرفوض " + ar(rejected) + " · للتعديل " + ar(edit) + "</span>";
}}

document.querySelectorAll(".card").forEach(card => {{
  const id = card.dataset.id;
  card.querySelectorAll("[data-status]").forEach(btn => {{
    btn.addEventListener("click", () => {{
      const status = btn.dataset.status;
      const current = state[id];
      if (current && current.status === status) {{
        delete state[id];
      }} else {{
        const note = card.querySelector(".note").value;
        state[id] = {{status, note}};
      }}
      save(); refresh();
    }});
  }});
  const noteEl = card.querySelector(".note");
  noteEl.addEventListener("input", () => {{
    if (!state[id]) return;
    state[id].note = noteEl.value;
    save();
  }});
}});

function today() {{
  const d = new Date();
  const pad = n => String(n).padStart(2, "0");
  return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
}}

document.getElementById("export").addEventListener("click", async () => {{
  const decisions = ITEMS.filter(item => state[item.id]).map(item => ({{
    id: item.id,
    status: state[item.id].status,
    note: state[item.id].note || "",
  }}));
  const payload = {{
    batch: BATCH,
    reviewer: document.getElementById("reviewer").value.trim() || "Mino",
    date: today(),
    decisions,
  }};
  const text = JSON.stringify(payload, null, 2);
  const out = document.getElementById("out");
  out.value = text;
  try {{
    await navigator.clipboard.writeText(text);
    const toast = document.getElementById("toast");
    toast.hidden = false;
    setTimeout(() => {{ toast.hidden = true; }}, 2500);
  }} catch (err) {{
    out.select();
  }}
  const blob = new Blob([text], {{type: "application/json"}});
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = "decisions-batch-" + String(BATCH).padStart(2, "0") + ".json";
  document.body.appendChild(link);
  link.click();
  link.remove();
}});

refresh();
</script>
</body>
</html>
"""


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=int, default=1, help="which batch of 25 to build (1-based)")
    parser.add_argument("--out", default=None, help="output path, defaults to review/batch-NN.html")
    args = parser.parse_args(argv[1:])

    records_by_stem = load_all(ROOT)
    ordered = ordered_for_review(records_by_stem)
    total_batches = (len(ordered) + BATCH_SIZE - 1) // BATCH_SIZE
    if not 1 <= args.batch <= total_batches:
        print(f"batch must be between 1 and {total_batches}")
        return 1
    batch_items = batch_slice(ordered, args.batch)
    if not batch_items:
        print("that batch is empty")
        return 1

    cards = "".join(render_item(record) for _, record in batch_items)
    items_json = json.dumps(
        [{"id": record["id"], "domain": record["domain"]} for _, record in batch_items],
        ensure_ascii=False,
    )
    page = TEMPLATE.format(
        batch=args.batch,
        batch_ar=ar(args.batch),
        total_batches_ar=ar(total_batches),
        count_ar=ar(len(batch_items)),
        cards=cards,
        items_json=items_json,
    )
    out = pathlib.Path(args.out) if args.out else ROOT / "review" / f"batch-{args.batch:02d}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    statuses: dict[str, int] = {}
    for _, record in batch_items:
        statuses[record["review"]["status"]] = statuses.get(record["review"]["status"], 0) + 1
    print(f"wrote {out} with {len(batch_items)} items (current status: {statuses})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
