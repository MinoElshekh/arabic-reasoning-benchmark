# المراجعة — Review

الأسئلة الثلاثمئة مسودات بمساعدة نموذج (`source: "llm_draft"`). لا يصبح أي سؤال `reviewed` إلا باعتماد فعلي في ورقة مراجعة، ويُكتب عندها اسم المراجع وتاريخه.

## الحلقة

```bash
python3 tools/build_review_sheet.py --batch 1     # يكتب review/batch-01.html
# تُفتح الورقة، يُراجع كل سؤال، ثم «نسخ القرارات» يخرج decisions-batch-01.json
python3 tools/apply_review.py --decisions review/decisions-batch-01.json
```

- `review/batch-01.html` … `batch-12.html`: الدفعات، ٢٥ سؤالًا لكل دفعة، بالتناوب بين المجالات الأربعة.
- `review/log.jsonl`: سجل كل قرار طُبِّق (المعرّف، المراجع، التاريخ، من حالة إلى حالة).
- `review/decisions-*.json`: ملفات القرارات المصدَّرة من الورقة.

## القواعد

- لا يُطبَّق قرار اعتماد بلا اسم مراجع، ولا رفض بلا سبب.
- «يحتاج تعديلًا» يبقي السؤال `draft` مع ملاحظة، ويُعاد إلى قائمة العمل.
- إعادة توليد البيانات (`tools/generate_questions.py`) تحفظ حالة المراجعة المسجَّلة، ولا تمسح اعتمادًا.
