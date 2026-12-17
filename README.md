<p align="center">
  <img src="assets/demo.gif" alt="الصفحة العامة: تصفّح الأسئلة، اكتب سلسلة استدلال، واحصل على التقييم" width="880">
</p>

# البنش مارك العربي للاستدلال · Arabic Reasoning Chain Benchmark

[![CI](https://github.com/MinoElshekh/arabic-reasoning-benchmark/actions/workflows/ci.yml/badge.svg)](https://github.com/MinoElshekh/arabic-reasoning-benchmark/actions/workflows/ci.yml)
[![Live demo](https://img.shields.io/badge/demo-live-c9a227)](https://minoelshekh.github.io/arabic-reasoning-benchmark/)
[![License: MIT](https://img.shields.io/badge/license-MIT-0f1b33)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-0f1b33)](api/requirements.txt)

**بنش مارك عربي يقيس سلسلة الاستدلال، لا الإجابة النهائية وحدها:** هل الخطوات صحيحة، ومترابطة، وكافية للوصول إلى النتيجة؟
**لماذا يهم:** إجابة صحيحة بسلسلة مكسورة تعني أن النموذج وصل بالحظ لا بالتفكير، وهذا بالضبط ما تخفيه المعايير التي تصحّح الإجابة فقط. هنا يُنشر الرقم صريحًا: `correct_but_broken`.
**كيف:** كل سؤال يحمل سلسلة مرجعية وخطوات مفتاحية ومصائد شائعة، ويُقيَّم بحكمين آليين مستقلين بلا معرفة بهوية النموذج، مع نشر اتفاق الحكّام (Cohen's kappa) وعينة مراجعة يدوية.

**جرّبه في دقيقة:** [الصفحة العامة](https://minoelshekh.github.io/arabic-reasoning-benchmark/) · أو شغّل الخدمة كاملة عندك:

```bash
docker build -t arabic-reasoning-benchmark .
docker run -p 8000:8000 arabic-reasoning-benchmark
# http://localhost:8000/  ·  توثيق الواجهة: http://localhost:8000/api/docs
```

## الفهرس

| القسم | ما فيه |
|---|---|
| [ما هذا البنش مارك](#ما-هذا-البنش-مارك) | الفكرة، والفرق عن معايير الإجابة فقط |
| [كيف يعمل](#كيف-يعمل) | السؤال، التقييم ثلاثي الأبعاد، والحكمان |
| [المحتوى الحالي](#حالة-المحتوى-في-هذه-النسخة) | ٣٠٠ سؤال في أربعة مجالات، كلها مسودات بمساعدة نموذج |
| [من كتب الأسئلة](#من-كتب-الأسئلة) | المصدر المسجَّل لكل سؤال، وما يعنيه «مراجَع» |
| [المراجعة](#مراجعة-الأسئلة) | ورقة المراجعة، دفعة ٢٥ سؤالًا، وتحويل الاعتماد إلى سجل |
| [الخدمة والواجهة](#خدمة-http) | HTTP API، الحاوية، والأوامر |
| [التشغيل والاختبارات](#تشغيل-سريع) | الأوامر المحلية وما تفحصه |
| [هيكل المستودع](#ما-في-المستودع) | الملفات ودور كل ملف |
| [English summary](#english-summary) | الملخص بالإنجليزية |

## ما هذا البنش مارك

معظم معايير تقييم الاستدلال مبنية بالإنجليزية، والقليل الموجود بالعربية يصحّح الإجابة النهائية فقط. النتيجة أن السؤال المهم يبقى بلا جواب: هل تفكر النماذج بالعربية بنفس جودة تفكيرها بالإنجليزية، وأين تنكسر السلسلة تحديدًا؟

هذا المستودع يعطي ثلاثة أشياء معًا: **بيانات** (أسئلة بسلسلة مرجعية ومصائد)، و**أداة تقييم** (خط أنابيب يعمل بلا مفتاح API على بيانات محفوظة)، و**خدمة** يمكن تشغيلها واختبارها من أي مكان.

## كيف يعمل

1. **السؤال** يُكتب كمسودة وفق مخطط صارم (`data/schema/question.schema.json`): السؤال، الخيارات، الإجابة، السلسلة المرجعية، الخطوات المفتاحية، والمصائد التي كُتب السؤال ليكشفها.
2. **التقييم الحتمي** يستخرج الإجابة النهائية من مخرجات النموذج ويطابقها، ويقيس تغطية الخطوات المفتاحية. هذا الجزء لا يعتمد على أي نموذج، ويعمل في الواجهة الحيّة.
3. **التقييم بالمعايير** يمرّ على سلسلة الاستدلال في ثلاث نقاط (صحة الخطوات، الترابط، الكفاية)، كل منها من ٠ إلى ٣، عبر حكمين آليين مستقلين. لا تُنشر درجة سلسلة بلا اتفاق الحكّام.

الرقم الذي يميز البنش مارك هو `correct_but_broken`: نسبة الإجابات الصحيحة التي سلسلتها لا تصمد. تقييم الإجابة وحدها يجعل هذه الفئة غير مرئية.

## English summary

An Arabic benchmark for **reasoning chains**, not just final answers: every item carries a reference chain, the key steps a correct chain must contain, and the traps the item was written to catch. Scoring is three rubric dimensions (step validity, coherence, sufficiency, 0-3 each) from two independent judges that never see the model's identity, plus two deterministic checks (final-answer match, chain/answer consistency). The headline number is `correct_but_broken`, the share of right answers whose reasoning does not hold up.

The repository ships the question set, the evaluation harness, an HTTP service that scores model output (FastAPI, one Docker container, interactive docs at `/api/docs`), a public demo page, and CI that validates the data, runs the tests, runs the harness with an offline stub judge, and builds and runs the image on every push. 300 items across logic, maths, science and general knowledge ship as ai-assisted drafts (`source: llm_draft`); none is described as human-written, and each becomes `reviewed` only after Mino approves it in a review batch. No model results are published yet.

---

## النص الأصلي للمشروع

بنش مارك مفتوح المصدر لقياس **سلسلة الاستدلال** في نماذج اللغة العربية، لا الإجابة النهائية فقط: هل الخطوات صحيحة، ومترابطة، وكافية للوصول إلى النتيجة؟

A rubric-based Arabic reasoning benchmark that scores the chain of thought, not only the final answer.

[![CI](https://github.com/MinoElshekh/arabic-reasoning-benchmark/actions/workflows/ci.yml/badge.svg)](https://github.com/MinoElshekh/arabic-reasoning-benchmark/actions/workflows/ci.yml)

**الموقع:** https://minoelshekh.github.io/arabic-reasoning-benchmark/ · **الواجهة (بعد التشغيل محليًا):** `http://localhost:8000/api/docs`

> **الحالة: v0.3، ٣٠٠ سؤال، كلها مسودات بمساعدة نموذج، وخدمة HTTP تعمل داخل حاوية.**
> لا نتائج نماذج حقيقية بعد: كل رقم في هذا الملف تجريبي، مولّد صناعيًا لاختبار خط الأنابيب، وليس مخرجات أي نموذج.
> الأسئلة الثلاثمئة `source = "llm_draft"`، و`review.status = "draft"` حتى تعتمدها مينو سؤالًا سؤالًا في ورقة المراجعة. المواصفات (المخطط، المعايير، خط التقييم) هي التصميم المعتمد.

---

## ما في المستودع

```
data/
  schema/question.schema.json    مخطط السؤال (JSON Schema 2020-12)
  questions/logic.jsonl          أول ١٠ أسئلة منطق (مسودات)
docs/
  rubric.md                      معايير تقييم السلسلة + تصنيف الأخطاء + بروتوكول المُقيِّم
  methodology.md                 المنهجية الكاملة، وحالة كل مرحلة
  review-guide.md                كيف تُراجع سؤالًا في ٩٠ ثانية
eval/
  normalize.py                   تطبيع النص العربي واستخراج الإجابة
  score.py                       التقييم الحتمي + تجميع الدرجات
  judge.py                       مُقيِّم rubric آلي (OpenAI-compatible) + بديل أوفلاين
  run_eval.py                    تشغيل التقييم على ملف تنبؤات
runners/
  run_models.py                  توليد التنبؤات من عدة نماذج
  models.example.json            قائمة نماذج نموذجية
tools/validate_data.py           فحص البيانات مقابل المخطط
tools/generate_questions.py      يبني data/questions من بنك الأسئلة، ويتحقق من كل جواب رقمي
tools/bank/                      بنك الأسئلة: وحدة لكل مجال، والأرقام تُحسب وتُتحقَّق هنا
tools/build_review_sheet.py      يبني ورقة مراجعة لدفعة من ٢٥ سؤالًا
tools/apply_review.py            يطبّق قرارات المراجعة على البيانات باسم المراجع
review/batch-01.html             ورقة الدفعة الأولى
tests/test_eval.py               اختبارات الجزء الحتمي
tests/test_api.py                اختبارات واجهة HTTP
tests/test_review.py             اختبارات المصدر والمراجعة والمولّد
api/app.py                       خدمة HTTP: الأسئلة، التقييم الحتمي، فحص سجل جديد
index.html                       الصفحة العامة: تصفّح الأسئلة وقيّم إجابة نموذج
Dockerfile                       صورة واحدة تخدم الصفحة والواجهة معًا
docker-compose.yml               تشغيل بأمر واحد
.github/workflows/ci.yml         فحص البيانات + الاختبارات + تشغيل التقييم + بناء الصورة
results/                         تنبؤات ونتائج (المجلد فارغ في النسخة النظيفة)
site/                            صفحة ثابتة أولى (هيكل سابق، تُترك كما هي)
paper/                           مخطط الورقة البحثية
```

## خدمة HTTP

```bash
docker build -t arabic-reasoning-benchmark .
docker run -p 8000:8000 arabic-reasoning-benchmark
# الصفحة:        http://localhost:8000/
# توثيق الواجهة: http://localhost:8000/api/docs
```

| المسار | الوظيفة |
|---|---|
| `GET /health` | حالة الخدمة وعدد الأسئلة |
| `GET /v1/stats` | توزيع الأسئلة على المجالات والصعوبة وحالة المراجعة |
| `GET /v1/questions` | قائمة الأسئلة، بترشيح `domain` و`difficulty`، والإجابة مخفية إلا بـ`include_gold=true` |
| `GET /v1/questions/{id}` | سؤال واحد |
| `POST /v1/score` | تقييم إجابة نموذج واحدة: استخراج الإجابة النهائية، مطابقتها، وتغطية الخطوات |
| `POST /v1/evaluate` | تقييم دفعة تنبؤات وإرجاع جدول الملخص |
| `POST /v1/questions/validate` | فحص سجل سؤال جديد مقابل المخطط قبل إضافته |
| `GET /v1/schema` | مخطط السؤال نفسه |

```bash
curl -s -X POST localhost:8000/v1/score \
  -H 'content-type: application/json' \
  -d '{"id":"logic-002","output":"نفي التالي يوجب نفي المقدم.\nالإجابة النهائية: لم يتأخر القطار عن موعده."}'
```

الخدمة تُرجع الجزء الحتمي فقط: صحة الإجابة النهائية وتغطية الخطوات المفتاحية.
درجة السلسلة وصحة الخطوات والترابط والكفاية تحتاج مُقيِّمًا بمفتاح API، وهي في `python -m eval.run_eval --judge api`، ولا تُلفَّق في الواجهة.

## حالة المحتوى في هذه النسخة

| المجال | عدد الأسئلة | المصدر |
|---|---|---|
| منطق | ٧٥ | مسودات بمساعدة نموذج |
| رياضيات | ٧٥ | مسودات بمساعدة نموذج، كل جواب رقمي محسوب ومُتحقَّق منه في المولّد |
| علوم | ٧٥ | مسودات بمساعدة نموذج، وكل جواب رقمي محسوب ومُتحقَّق منه |
| ثقافة عامة | ٧٥ | مسودات بمساعدة نموذج |
| **الإجمالي** | **٣٠٠** | كلها `source = "llm_draft"` و`review.status = "draft"` حتى الاعتماد |

## من كتب الأسئلة

الأسئلة الثلاثمئة كلها **مسودات بمساعدة نموذج لغوي**، ويحمل كل سجل `source: "llm_draft"`. لا يوجد في هذا المستودع سؤال واحد موصوف بأنه مكتوب بخط يد بشري، ولا سؤال واحد موصوف بأنه مراجَع بشريًا قبل أن يراجعه إنسان فعلًا.

- الحالة الافتراضية لكل سؤال: `review.status = "draft"`.
- لا يصبح السؤال `reviewed` إلا باعتماد مينو له في ورقة المراجعة، وحينها يُكتب اسمها وتاريخ المراجعة في السجل نفسه.
- السؤال المرفوض يبقى `rejected` مع سبب الرفض، لأن معدل الرفض رقم يُنشر.
- الأسئلة المعلَّمة «يحتاج تعديلًا» تبقى `draft` مع ملاحظة المراجع، وتُعاد بعد التعديل.

التمييز مقصود: بنش مارك يدّعي تأليفًا بشريًا لا يملكه يخسر مصداقيته في أول سؤال عن المنهجية، وأول ما يُسأل عنه أي dataset هو من كتبه وكيف رُوجع.

## المراجعة

المراجعة تجري على دفعات من ٢٥ سؤالًا، والأسئلة موزّعة على الدفعات بالتناوب بين المجالات الأربعة:

```bash
python3 tools/build_review_sheet.py --batch 1      # يكتب review/batch-01.html
```

تُفتح الورقة في المتصفح: السؤال واختياراته، والإجابة المرجعية معلَّمة، وتحتها السلسلة المرجعية والخطوات المفتاحية والمصائد. لكل سؤال ثلاثة أزرار (اعتماد، يحتاج تعديلًا، رفض) وحقل ملاحظة، ثم زر «نسخ القرارات» يخرج ملف JSON صغيرًا يُطبَّق:

```bash
python3 tools/apply_review.py --decisions review/decisions-batch-01.json
```

بعد التطبيق يصبح كل سؤال معتمد `review.status = "reviewed"` باسم المراجع وتاريخه، ويُسجَّل كل تغيير في `review/log.jsonl`. اختيارات الورقة محفوظة في المتصفح، فلا تضيع إذا أُغلقت الصفحة. ولا يُغيَّر أي سجل قبل تطبيق القرارات.

## توليد الأسئلة

الأسئلة مكتوبة في `tools/bank/` (وحدة لكل مجال)، ويُبنى منها ملف البيانات:

```bash
python3 tools/generate_questions.py            # يعيد كتابة data/questions/*.jsonl
python3 tools/generate_questions.py --check     # يتحقق أن الملفات مطابقة للمولّد (يعمل في CI)
```

كل جواب رقمي في الرياضيات والعلوم يُحسب في الشيفرة ويُتحقَّق منه بـ`assert` قبل كتابة الملف، فلا يدخل رقم لم يُحسب. والمولّد يوزّع موقع الإجابة الصحيحة على المواضع الأربعة بالتساوي داخل كل مجال، حتى لا يُجاب السؤال بمعرفة الموضع. كما يحفظ حالة المراجعة المسجَّلة، فلا يمسح اعتمادًا سابقًا عند إعادة التوليد.

## تشغيل سريع

```bash
python3 tools/validate_data.py                        # فحص البيانات
python3 -m unittest discover -s tests                 # الاختبارات
python3 runners/run_models.py --models runners/models.example.json \
    --questions data/questions/logic.jsonl --dry-run  # عرض الـprompt دون استدعاء
python3 -m eval.run_eval \
    --questions data/questions/logic.jsonl \
    --predictions results/raw/predictions.example.jsonl \
    --judge stub --stub-fixtures eval/fixtures/judge_stub_example.jsonl \
    --out results/scored.example.jsonl --summary results/summary.example.md
```

بلا مفاتيح API: الأمر الأخير يعمل كاملًا على تنبؤات وأحكام تجريبية محفوظة، للتأكد من أن خط الأنابيب سليم.

## التصميم في خمس نقاط

1. **٣٠٠ سؤال** موزعة على المنطق والرياضيات والثقافة العامة والعلوم، كل سؤال يُكتب كمسودة ثم يُراجع يدويًا قبل اعتماده.
2. **كل سؤال يحمل سلسلة استدلال مرجعية** وخطوات مفتاحية ومصائد شائعة، حتى يكون التقييم مقابل معيار لا مقابل انطباع.
3. **التقييم ثلاثي الأبعاد**: صحة الخطوات، الترابط، الكفاية (كل بُعد ٠-٣)، إضافة إلى حكمين حتميين: صحة الإجابة النهائية، واتساق السلسلة مع الإجابة المعلنة.
4. **حكمان آليان مستقلان** لكل سلسلة، بلا معرفة بهوية النموذج، مع نشر اتفاق الحكّام (Cohen's kappa) وعينة مراجعة يدوية ١٠٪. لا يُنشر جدول نتائج بلا هذين الرقمين.
5. **الرقم المميز للبنش مارك** هو `correct_but_broken`: نسبة الإجابات الصحيحة التي سلسلتها غير كافية أو غير مترابطة. تقييم الإجابة وحدها يخفي هذه الفئة تمامًا.

## شكل السؤال

```json
{
  "id": "logic-002",
  "domain": "logic",
  "subdomain": "modus_tollens",
  "difficulty": "medium",
  "question_ar": "إذا تأخر القطار عن موعده، فسيفوتني الاجتماع. لم يفتني الاجتماع. أي استنتاج يلزم بالضرورة؟",
  "options_ar": ["تأخر القطار عن موعده.", "لم يتأخر القطار عن موعده.", "...", "..."],
  "answer_index": 1,
  "reference_chain_ar": ["...", "..."],
  "key_steps_ar": ["...", "..."],
  "common_traps_ar": ["..."],
  "question_en": null,
  "translation_status": "none",
  "source": "llm_draft",
  "review": {"status": "draft", "reviewer": null, "date": null, "notes": null},
  "version": 1
}
```

المخطط الكامل: `data/schema/question.schema.json`.

## نتيجة التشغيل التجريبي (بيانات صناعية، ليست نتائج نماذج)

| المقياس | القيمة |
|---|---|
| دقة الإجابة النهائية | ٩٠٪ |
| درجة السلسلة | ٠٫٨٤ |
| الأسئلة الناجحة (إجابة + سلسلة) | ٧٠٪ |
| إجابة صحيحة بسلسلة مكسورة | ٢٠٪ |

الفارق بين ٩٠٪ و٧٠٪ هو بالضبط ما يقيسه البنش مارك. التنبؤات هنا مكتوبة صناعيًا لاختبار الكود، وليست مخرجات أي نموذج.

## ما لم يُنجز بعد

- المراجعة: الأسئلة الثلاثمئة الآن `draft`. ورقة الدفعة الأولى جاهزة في `review/batch-01.html`، وبعدها إحدى عشرة دفعة.
- ترجمة الأسئلة إلى الإنجليزية (`question_en`) للمرحلة الثانية: الحقل `null` في كل الأسئلة الآن.
- مفاتيح API لتشغيل النماذج فعليًا؛ التقييم الحالي يعمل على تنبؤات تجريبية محفوظة.
- النسخ الإنجليزية (المرحلة الثانية: فجوة الاستدلال بين اللغات).
- الورقة البحثية: مخطط فقط.
- استضافة دائمة للخدمة: الصورة جاهزة للتشغيل على أي مستضيف حاويات، لكن لا عنوان دائم منشور بعد. الصفحة العامة تعمل على GitHub Pages وتقيّم داخل المتصفح بنفس القواعد الحتمية.

## الترخيص

MIT للكود. بيانات الأسئلة: CC BY 4.0 عند النشر، مع نسبة واضحة لكل من ساهم في المراجعة.
