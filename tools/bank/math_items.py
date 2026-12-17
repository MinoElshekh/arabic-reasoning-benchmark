"""Maths items. Every numeric answer below is computed and asserted."""
from .build import ar, item, percent

ITEMS = []

# --- percentages -------------------------------------------------------------
p0 = 200
p1 = round(p0 * 1.15)          # 230
p2 = round(p1 * 0.9)           # 207
assert (p0, p1, p2) == (200, 230, 207)
ITEMS.append(item("math", "percentage_change", "easy",
    f"سعر قميص {ar(p0)} جنيهًا. ارتفع سعره بنسبة {percent(15)}، ثم انخفض السعر الجديد بنسبة {percent(10)}. ما السعر النهائي؟",
    f"{ar(p2)} جنيهًا",
    [f"{ar(210)} جنيهًا", f"{ar(205)} جنيهًا", f"{ar(215)} جنيهًا"],
    ["الارتفاع ١٥٪ من ٢٠٠ يساوي ٣٠، فيصبح السعر ٢٣٠ جنيهًا.",
     "الانخفاض ١٠٪ يُحسب على السعر الجديد ٢٣٠ لا على السعر الأصلي، أي ٢٣ جنيهًا.",
     f"السعر النهائي ٢٣٠ − ٢٣ = {ar(p2)} جنيهًا."],
    ["الارتفاع ٣٠ جنيهًا", "السعر بعد الارتفاع ٢٣٠", "الانخفاض على السعر الجديد", f"السعر النهائي {ar(p2)}"],
    ["جمع النسبتين (١٥٪ − ١٠٪ = ٥٪) والوصول إلى ٢١٠", "حساب الانخفاض على السعر الأصلي لا على السعر الجديد"],
    ans=2))

p0 = 750
after_first = round(p0 * 0.80)
final = round(after_first * 0.90)
assert (after_first, final) == (600, 540)
ITEMS.append(item("math", "percentage_change", "medium",
    f"سعر حقيبة {ar(p0)} جنيهًا. عُرضت بخصم {percent(20)}، ثم مُنح خصم إضافي {percent(10)} على السعر المخفَّض. ما السعر الذي يدفعه المشتري؟",
    f"{ar(final)} جنيهًا",
    [f"{ar(525)} جنيهًا", f"{ar(550)} جنيهًا", f"{ar(500)} جنيهًا"],
    [f"الخصم الأول {percent(20)} من {ar(p0)} يساوي {ar(150)}، فالسعر {ar(after_first)} جنيهًا.",
     f"الخصم الثاني {percent(10)} يُحسب على {ar(after_first)} لا على السعر الأصلي، أي {ar(60)} جنيهًا.",
     f"السعر المدفوع {ar(after_first)} − {ar(60)} = {ar(final)} جنيهًا."],
    [f"الخصم الأول {ar(150)}", f"السعر بعد الخصم الأول {ar(after_first)}", "الخصم الثاني على السعر المخفَّض", f"السعر النهائي {ar(final)}"],
    ["جمع الخصمين إلى ٣٠٪ والوصول إلى ٥٢٥", "حساب الخصم الثاني على السعر الأصلي فيصبح ٥٢٥ أيضًا أو أقل"],
    ans=1))

salary = 1200
up = round(salary * 1.10)
down = round(up * 0.90)
assert (up, down) == (1320, 1188)
ITEMS.append(item("math", "percentage_change", "hard",
    f"راتب شهري {ar(salary)} جنيهًا. زاد بنسبة {percent(10)} في يناير، ثم خُفِّض بنسبة {percent(10)} في يوليو. بكم يصبح الراتب بعد التخفيض، وهل عاد إلى قيمته الأولى؟",
    f"{ar(down)} جنيهًا، أي أقل من الراتب الأول",
    [f"{ar(salary)} جنيهًا، أي عاد إلى قيمته الأولى",
     f"{ar(down)} جنيهًا، أي أعلى من الراتب الأول",
     f"{ar(up)} جنيهًا، لأن التخفيض لم يُطبَّق"],
    [f"الزيادة {percent(10)} من {ar(salary)} تساوي {ar(120)}، فيصبح الراتب {ar(up)} جنيهًا.",
     f"التخفيض {percent(10)} يُحسب على {ar(up)} لا على الراتب الأول، أي {ar(132)} جنيهًا.",
     f"الراتب بعد التخفيض {ar(up)} − {ar(132)} = {ar(down)} جنيهًا، وهو أقل من {ar(salary)} لأن النسبة الثانية طُبِّقت على أساس أكبر."],
    [f"الزيادة {ar(120)}", f"الراتب بعد الزيادة {ar(up)}", "التخفيض على الأساس الجديد", f"النتيجة {ar(down)} وهي أقل من الأصل"],
    ["افتراض أن زيادة ١٠٪ ثم تخفيض ١٠٪ يعيدان الراتب إلى أصله", "حساب التخفيض على الراتب الأول فيصبح ١٠٨٠"],
    ans=0))

# --- proportion --------------------------------------------------------------
kg_price = 36
unit_price = kg_price // 4
seven = unit_price * 7
assert unit_price == 9 and seven == 63
ITEMS.append(item("math", "direct_proportion", "easy",
    f"ثمن {ar(4)} كيلوغرامات من البرتقال {ar(kg_price)} جنيهًا، والسعر يزيد بمقدار ثابت مع الوزن. كم ثمن {ar(7)} كيلوغرامات؟",
    f"{ar(seven)} جنيهًا",
    [f"{ar(56)} جنيهًا", f"{ar(70)} جنيهًا", f"{ar(72)} جنيهًا"],
    [f"ثمن الكيلوغرام الواحد {ar(kg_price)} ÷ {ar(4)} = {ar(unit_price)} جنيهًا.",
     f"ثمن {ar(7)} كيلوغرامات {ar(unit_price)} × {ar(7)} = {ar(seven)} جنيهًا.",
     "العلاقة طردية: مضاعفة الوزن تضاعف الثمن."],
    [f"ثمن الكيلو {ar(unit_price)}", f"الضرب في {ar(7)}", f"النتيجة {ar(seven)}"],
    ["إضافة ٣ كيلوغرامات بإضافة ٣ جنيهات فقط", "حساب الثمن بضرب ٤ × ٧ ثم إضافة ٣٦"],
    ans=3))

base_grams = 450
base_servings = 6
per_serving = base_grams // base_servings
grams10 = per_serving * 10
assert (per_serving, grams10) == (75, 750)
ITEMS.append(item("math", "direct_proportion", "medium",
    f"وصفة لـ{ar(base_servings)} أشخاص تحتاج {ar(base_grams)} غرامًا من الأرز. ما كمية الأرز اللازمة لـ{ar(10)} أشخاص إذا حُفظت النسبة نفسها لكل شخص؟",
    f"{ar(grams10)} غرامًا",
    [f"{ar(675)} غرامًا", f"{ar(800)} غرامًا", f"{ar(900)} غرامًا"],
    [f"نصيب الشخص الواحد {ar(base_grams)} ÷ {ar(base_servings)} = {ar(per_serving)} غرامًا.",
     f"لـ{ar(10)} أشخاص: {ar(per_serving)} × {ar(10)} = {ar(grams10)} غرامًا.",
     "النسبة طردية، فتُضرب حصة الفرد في العدد الجديد لا يُضاف فرق ثابت."],
    [f"حصة الفرد {ar(per_serving)} غرامًا", f"الضرب في {ar(10)}", f"النتيجة {ar(grams10)} غرامًا"],
    ["إضافة ٤٥٠ غرامًا لكل شخص إضافي", "حساب الفرق ١٠ − ٦ = ٤ ثم إضافة ٤٥٠"],
    ans=2))

workers = 6
days = 8
total_work = workers * days
new_workers = 4
new_days = total_work // new_workers
assert (total_work, new_days) == (48, 12)
ITEMS.append(item("math", "inverse_proportion", "easy",
    f"يُنجز {ar(workers)} عمال عملًا في {ar(days)} أيام، بمعدل عمل واحد لكل عامل. في كم يوم يُنجزه {ar(new_workers)} عمال بالمعدل نفسه؟",
    f"{ar(new_days)} يومًا",
    [f"{ar(6)} أيام", f"{ar(16)} يومًا", f"{ar(10)} أيام"],
    [f"حجم العمل {ar(workers)} × {ar(days)} = {ar(total_work)} يوم عمل.",
     f"بـ{ar(new_workers)} عمال: {ar(total_work)} ÷ {ar(new_workers)} = {ar(new_days)} يومًا.",
     "العلاقة عكسية: تقليل العدد يزيد المدة، فلا تُطرح الأيام."],
    [f"حجم العمل {ar(total_work)} يوم عمل", f"القسمة على {ar(new_workers)} عمال", f"النتيجة {ar(new_days)} يومًا"],
    ["طرح الفرق: ٨ − ٢ = ٦ أيام", "التناسب الطردي فيصبح ٥٫٣ أيام"],
    ans=1))

workers = 8
plan_days = 15
work_total = workers * plan_days
done = workers * 6
remaining = work_total - done
remaining_workers = workers - 2
extra_days = remaining // remaining_workers
total_days = 6 + extra_days
assert (work_total, done, remaining, extra_days, total_days) == (120, 48, 72, 12, 18)
ITEMS.append(item("math", "inverse_proportion", "hard",
    f"اتُّفق مع {ar(workers)} عمال على إنجاز عمل في {ar(plan_days)} يومًا. بعد {ar(6)} أيام كاملة، انسحب عاملان. في كم يوم يُنجز الباقون العمل كله من البداية، إذا بقي معدل كل عامل ثابتًا؟",
    f"{ar(total_days)} يومًا",
    [f"{ar(15)} يومًا", f"{ar(20)} يومًا", f"{ar(21)} يومًا"],
    [f"حجم العمل {ar(workers)} × {ar(plan_days)} = {ar(work_total)} يوم عمل.",
     f"ما أُنجز في {ar(6)} أيام: {ar(workers)} × {ar(6)} = {ar(done)} يوم عمل، والباقي {ar(remaining)}.",
     f"الباقي يُنجزه {ar(remaining_workers)} عمال: {ar(remaining)} ÷ {ar(remaining_workers)} = {ar(extra_days)} يومًا.",
     f"المدة الكلية من البداية {ar(6)} + {ar(extra_days)} = {ar(total_days)} يومًا."],
    [f"حجم العمل {ar(work_total)}", f"المُنجز {ar(done)} والباقي {ar(remaining)}", f"الباقي على {ar(remaining_workers)} عمال = {ar(extra_days)} يومًا", f"الجمع مع الأيام الستة = {ar(total_days)}"],
    ["حساب المدة الباقية على العدد الأصلي ٨ عمال فتصبح ٩ أيام", "إهمال الأيام الستة المنقضية والاكتفاء بـ١٢"],
    ans=0))

# --- averages ----------------------------------------------------------------
count, avg = 5, 12
total_sum = count * avg
removed = 20
new_avg = (total_sum - removed) // (count - 1)
assert (total_sum, new_avg) == (60, 10)
ITEMS.append(item("math", "average", "easy",
    f"متوسط {ar(count)} أعداد يساوي {ar(avg)}. حُذف منها العدد {ar(removed)}. ما متوسط الأعداد الباقية؟",
    ar(new_avg),
    [ar(8), ar(11), ar(12)],
    [f"مجموع الأعداد الخمسة {ar(count)} × {ar(avg)} = {ar(total_sum)}.",
     f"بعد حذف {ar(removed)} يصبح المجموع {ar(total_sum - removed)} لـ{ar(count - 1)} أعداد.",
     f"المتوسط الجديد {ar(total_sum - removed)} ÷ {ar(count - 1)} = {ar(new_avg)}."],
    [f"المجموع الأصلي {ar(total_sum)}", f"المجموع بعد الحذف {ar(total_sum - removed)}", f"القسمة على {ar(count - 1)}"],
    ["طرح ٢٠ من المتوسط مباشرة فيصبح سالبًا أو صفرًا", "قسمة المجموع الجديد على العدد الأصلي ٥"],
    ans=3))

exams, current_avg = 6, 74
have = exams * current_avg
target_total = 8 * 80
needed = target_total - have
needed_avg = needed // 2
assert (have, target_total, needed, needed_avg) == (444, 640, 196, 98)
ITEMS.append(item("math", "average", "medium",
    f"حصل طالب على متوسط {ar(current_avg)} في {ar(exams)} اختبارات. كم يجب أن يكون متوسط الاختبارين الأخيرين ليصبح متوسط الاختبارات الثمانية {ar(80)}؟",
    ar(needed_avg),
    [ar(86), ar(90), ar(96)],
    [f"مجموع درجات الاختبارات الستة {ar(exams)} × {ar(current_avg)} = {ar(have)}.",
     f"المجموع المطلوب لثمانية اختبارات بمتوسط {ar(80)} هو {ar(target_total)}.",
     f"الباقي للاختبارين {ar(target_total)} − {ar(have)} = {ar(needed)}، ومتوسطهما {ar(needed)} ÷ ٢ = {ar(needed_avg)}."],
    [f"المجموع الحالي {ar(have)}", f"المجموع المطلوب {ar(target_total)}", f"الباقي {ar(needed)}", f"المتوسط المطلوب {ar(needed_avg)}"],
    ["حساب الفرق بين المتوسطين (٨٠ − ٧٤ = ٦) وإضافته إلى ٧٤", "قسمة الباقي على عدد الاختبارات الثمانية"],
    ans=2))

speed_out, speed_back = 60, 40
distance = 120
time_out = distance // speed_out
time_back = distance // speed_back
avg_speed = (2 * distance) // (time_out + time_back)
assert (time_out, time_back, avg_speed) == (2, 3, 48)
ITEMS.append(item("math", "average", "medium",
    f"قطع سائق مسافة {ar(distance)} كيلومترًا في اتجاه بسرعة {ar(speed_out)} كم/س، ثم عاد بالمسار نفسه بسرعة {ar(speed_back)} كم/س. ما متوسط سرعته للرحلة كاملة؟",
    f"{ar(avg_speed)} كم/س",
    [f"{ar(50)} كم/س", f"{ar(45)} كم/س", f"{ar(52)} كم/س"],
    [f"زمن الذهاب {ar(distance)} ÷ {ar(speed_out)} = {ar(time_out)} ساعتين، وزمن العودة {ar(distance)} ÷ {ar(speed_back)} = {ar(time_back)} ساعات.",
     f"المسافة الكلية {ar(2 * distance)} كيلومترًا، والزمن الكلي {ar(time_out + time_back)} ساعات.",
     f"المتوسط {ar(2 * distance)} ÷ {ar(time_out + time_back)} = {ar(avg_speed)} كم/س، وليس متوسط السرعتين (٥٠)."],
    [f"زمن الذهاب {ar(time_out)} ساعتين", f"زمن العودة {ar(time_back)} ساعات", "المسافة الكلية على الزمن الكلي", f"المتوسط {ar(avg_speed)}"],
    ["أخذ متوسط السرعتين (٦٠ + ٤٠) ÷ ٢ = ٥٠", "حساب الزمن على السرعة الأعلى وحدها"],
    ans=0))

mid_term, mid_weight = 80, 30
project, project_weight = 90, 20
final, final_weight = 70, 50
weighted = (mid_term * mid_weight + project * project_weight + final * final_weight) // 100
assert weighted == 77 and mid_weight + project_weight + final_weight == 100
ITEMS.append(item("math", "weighted_average", "hard",
    f"درجة طالب تُحسب بأوزان: اختبار منتصف الفصل {percent(mid_weight)} بدرجة {ar(mid_term)}، مشروع {percent(project_weight)} بدرجة {ar(project)}، اختبار نهائي {percent(final_weight)} بدرجة {ar(final)}. ما الدرجة النهائية الموزونة؟",
    ar(weighted),
    [ar(80), ar(75), ar(79)],
    [f"نصيب منتصف الفصل {ar(mid_term)} × {ar(mid_weight)}٪ = {ar(mid_term * mid_weight // 100)}.",
     f"نصيب المشروع {ar(project)} × {ar(project_weight)}٪ = {ar(project * project_weight // 100)}.",
     f"نصيب النهائي {ar(final)} × {ar(final_weight)}٪ = {ar(final * final_weight // 100)}.",
     f"المجموع {ar(mid_term * mid_weight // 100)} + {ar(project * project_weight // 100)} + {ar(final * final_weight // 100)} = {ar(weighted)}."],
    ["ضرب كل درجة في وزنها", "جمع الأنصبة الثلاثة", f"النتيجة {ar(weighted)}"],
    ["حساب المتوسط الحسابي البسيط (٨٠)", "قسمة المجموع على ٣ بدلًا من ١٠٠"],
    ans=1))

# --- ratios ------------------------------------------------------------------
money, a_parts, b_parts = 2400, 3, 5
part_value = money // (a_parts + b_parts)
small_share = part_value * a_parts
big_share = part_value * b_parts
assert (part_value, small_share, big_share) == (300, 900, 1500)
ITEMS.append(item("math", "ratio_share", "easy",
    f"وُزِّع مبلغ {ar(money)} جنيهًا بين شخصين بنسبة {ar(a_parts)} : {ar(b_parts)}. كم نصيب صاحب النسبة الأصغر؟",
    f"{ar(small_share)} جنيهًا",
    [f"{ar(800)} جنيهًا", f"{ar(big_share)} جنيهًا", f"{ar(1200)} جنيهًا"],
    [f"مجموع الأجزاء {ar(a_parts)} + {ar(b_parts)} = {ar(a_parts + b_parts)} أجزاء.",
     f"قيمة الجزء الواحد {ar(money)} ÷ {ar(a_parts + b_parts)} = {ar(part_value)} جنيهًا.",
     f"نصيب الأصغر {ar(part_value)} × {ar(a_parts)} = {ar(small_share)} جنيهًا."],
    [f"مجموع الأجزاء {ar(a_parts + b_parts)}", f"قيمة الجزء {ar(part_value)}", f"النصيب الأصغر {ar(small_share)}"],
    ["قسمة المبلغ على ٢ ثم تعديله قليلًا", "إعطاء صاحب النسبة الأصغر النصيب الأكبر"],
    ans=2))

paint_total, blue_parts, white_parts = 15, 2, 3
unit = paint_total // (blue_parts + white_parts)
blue = unit * blue_parts
white = unit * white_parts
assert (unit, blue, white) == (3, 6, 9)
ITEMS.append(item("math", "ratio_share", "medium",
    f"خُلطت {ar(paint_total)} لترات من الدهان من لونين بنسبة {ar(blue_parts)} : {ar(white_parts)}. كم لترًا من اللون الأول؟",
    f"{ar(blue)} لترات",
    [f"{ar(white)} لترات", f"{ar(5)} لترات", f"{ar(7.5)} لترات"],
    [f"مجموع الأجزاء {ar(blue_parts + white_parts)}، وقيمة الجزء {ar(paint_total)} ÷ {ar(blue_parts + white_parts)} = {ar(unit)} لترات.",
     f"اللون الأول {ar(unit)} × {ar(blue_parts)} = {ar(blue)} لترات.",
     f"اللون الثاني {ar(unit)} × {ar(white_parts)} = {ar(white)} لترات، والمجموع {ar(paint_total)}."],
    [f"قيمة الجزء {ar(unit)} لترات", f"الضرب في {ar(blue_parts)}", f"النتيجة {ar(blue)} لترات"],
    ["قسمة المجموع على ٢ بالتساوي", "أخذ النسبة ٢ : ٣ على أنها ٢ لتر و٣ لترات فقط"],
    ans=0))

profit, p1, p2, p3 = 48000, 2, 3, 5
part = profit // (p1 + p2 + p3)
shares = [part * p for p in (p1, p2, p3)]
assert shares == [9600, 14400, 24000] and sum(shares) == profit
ITEMS.append(item("math", "ratio_share", "hard",
    f"اقتسم ثلاثة شركاء ربحًا قدره {ar(profit)} جنيهًا بنسبة {ar(p1)} : {ar(p2)} : {ar(p3)}. كم نصيب صاحب النسبة الأكبر؟",
    f"{ar(shares[2])} جنيهًا",
    [f"{ar(shares[0])} جنيهًا", f"{ar(shares[1])} جنيهًا", f"{ar(20000)} جنيهًا"],
    [f"مجموع الأجزاء {ar(p1)} + {ar(p2)} + {ar(p3)} = {ar(p1 + p2 + p3)}.",
     f"قيمة الجزء {ar(profit)} ÷ {ar(p1 + p2 + p3)} = {ar(part)} جنيهًا.",
     f"نصيب الأكبر {ar(part)} × {ar(p3)} = {ar(shares[2])} جنيهًا، والنصيبان الآخران {ar(shares[0])} و{ar(shares[1])}."],
    [f"مجموع الأجزاء {ar(p1 + p2 + p3)}", f"قيمة الجزء {ar(part)}", f"النصيب الأكبر {ar(shares[2])}"],
    ["قسمة الربح على ٣ بالتساوي", "حساب النصيب الأكبر بضرب الجزء في ٤ بدلًا من ٥"],
    ans=3))

# --- work rates --------------------------------------------------------------
a_days, b_days = 12, 24
a_rate, b_rate = 1 / a_days, 1 / b_days
together = 1 / (a_rate + b_rate)
assert abs(together - 8) < 1e-9
ITEMS.append(item("math", "work_rate", "medium",
    f"ينجز عامل العمل وحده في {ar(a_days)} يومًا، وينجزه عامل ثانٍ وحده في {ar(b_days)} يومًا. إذا عملا معًا بالمعدل نفسه، في كم يوم ينجزان العمل؟",
    f"{ar(int(round(together)))} أيام",
    [f"{ar(6)} أيام", f"{ar(9)} أيام", f"{ar(18)} يومًا"],
    [f"معدل الأول ١/{ar(a_days)} من العمل يوميًا، ومعدل الثاني ١/{ar(b_days)}.",
     f"معدلهما معًا ١/{ar(a_days)} + ١/{ar(b_days)} = ٣/٢٤ = ١/٨ من العمل يوميًا.",
     f"إذن ينجزان العمل في {ar(8)} أيام."],
    ["معدل الأول ١/١٢", "معدل الثاني ١/٢٤", "جمع المعدلين = ١/٨", "الزمن ٨ أيام"],
    ["أخذ متوسط المدد (١٢ + ٢٤) ÷ ٢ = ١٨", "طرح المعدلين بدلًا من جمعهما"],
    ans=1))

a_days, b_days = 10, 15
units = 30
a_rate, b_rate = units // a_days, units // b_days
first_phase = (a_rate + b_rate) * 4
rest = units - first_phase
extra = rest // b_rate
total = 4 + extra
assert (a_rate, b_rate, first_phase, rest, extra, total) == (3, 2, 20, 10, 5, 9)
ITEMS.append(item("math", "work_rate", "hard",
    f"ينجز عامل العمل في {ar(a_days)} أيام، وينجزه ثانٍ في {ar(b_days)} يومًا. بدآ معًا، وبعد {ar(4)} أيام تُرك الأول العمل وحده للثاني. في كم يوم من البداية ينتهي العمل؟",
    f"{ar(total)} أيام",
    [f"{ar(6)} أيام", f"{ar(8)} أيام", f"{ar(10)} أيام"],
    [f"نعبّر عن العمل بـ{ar(units)} وحدة: معدل الأول {ar(units)} ÷ {ar(a_days)} = {ar(a_rate)} وحدات يوميًا، ومعدل الثاني {ar(b_rate)}.",
     f"في {ar(4)} أيام أنجزا ({ar(a_rate)} + {ar(b_rate)}) × {ar(4)} = {ar(first_phase)} وحدة، والباقي {ar(rest)}.",
     f"الباقي على الثاني وحده {ar(rest)} ÷ {ar(b_rate)} = {ar(extra)} أيام.",
     f"المدة من البداية {ar(4)} + {ar(extra)} = {ar(total)} أيام."],
    [f"معدلا العمل {ar(a_rate)} و{ar(b_rate)}", f"المُنجز في ٤ أيام {ar(first_phase)}", f"الباقي {ar(rest)} على الثاني = {ar(extra)} أيام", f"المجموع {ar(total)}"],
    ["إهمال عمل العامل الأول بعد تركه للعمل فتصبح المدة ١٥", "حساب الباقي على معدل العاملين معًا"],
    ans=0))

# --- speed and distance ------------------------------------------------------
distance, hours = 240, 3
speed = distance // hours
assert speed == 80
ITEMS.append(item("math", "speed_distance", "easy",
    f"قطعت حافلة {ar(distance)} كيلومترًا في {ar(hours)} ساعات بسرعة ثابتة. ما سرعتها بالكيلومتر في الساعة؟",
    f"{ar(speed)} كم/س",
    [f"{ar(60)} كم/س", f"{ar(72)} كم/س", f"{ar(90)} كم/س"],
    [f"السرعة = المسافة ÷ الزمن = {ar(distance)} ÷ {ar(hours)} = {ar(speed)} كم/س.",
     "الوحدات متوافقة (كيلومتر وساعة) فلا حاجة إلى تحويل."],
    [f"القسمة {ar(distance)} ÷ {ar(hours)}", f"النتيجة {ar(speed)} كم/س"],
    ["ضرب المسافة في الزمن بدلًا من القسمة", "قسمة الزمن على المسافة"],
    ans=2))

gap, s1, s2 = 300, 60, 40
meet = gap // (s1 + s2)
assert meet == 3
ITEMS.append(item("math", "speed_distance", "medium",
    f"تبعد مدينتان {ar(gap)} كيلومترًا. انطلقت سيارة من الأولى بسرعة {ar(s1)} كم/س، وسيارة أخرى من الثانية في اللحظة نفسها نحو الأولى بسرعة {ar(s2)} كم/س. بعد كم ساعة تلتقيان؟",
    f"{ar(meet)} ساعات",
    [f"{ar(5)} ساعات", f"{ar(2.5)} ساعات", f"{ar(4)} ساعات"],
    [f"السيارتان تقتربان من بعضهما بسرعة {ar(s1)} + {ar(s2)} = {ar(s1 + s2)} كم/س.",
     f"زمن اللقاء {ar(gap)} ÷ {ar(s1 + s2)} = {ar(meet)} ساعات.",
     f"في هذه المدة تقطع الأولى {ar(s1 * meet)} كم والثانية {ar(s2 * meet)} كم، ومجموعهما {ar(gap)}."],
    [f"السرعة النسبية {ar(s1 + s2)} كم/س", f"المسافة ÷ السرعة النسبية = {ar(meet)} ساعات", "التحقق من مجموع المسافتين"],
    ["قسمة المسافة على سرعة إحدى السيارتين", "طرح السرعتين بدلًا من جمعهما"],
    ans=3))

# --- profit and loss ---------------------------------------------------------
cost, price = 400, 500
profit = price - cost
profit_pct = profit * 100 // cost
assert (profit, profit_pct) == (100, 25)
ITEMS.append(item("math", "profit_loss", "easy",
    f"اشترى تاجر سلعة بـ{ar(cost)} جنيهًا وباعها بـ{ar(price)} جنيهًا. ما نسبة الربح من سعر الشراء؟",
    percent(profit_pct),
    [percent(20), percent(30), percent(80)],
    [f"الربح {ar(price)} − {ar(cost)} = {ar(profit)} جنيهًا.",
     f"النسبة تُحسب على سعر الشراء: {ar(profit)} ÷ {ar(cost)} = ١/٤ = {percent(profit_pct)}.",
     "حساب النسبة على سعر البيع خطأ، لأنه يغيّر الأساس."],
    [f"الربح {ar(profit)} جنيهًا", f"القسمة على سعر الشراء {ar(cost)}", f"النسبة {percent(profit_pct)}"],
    ["حساب الربح كنسبة من سعر البيع (٢٠٪)", "اعتبار الربح ١٠٠ جنيه نسبة ١٠٠٪"],
    ans=0))

cost, markup, discount = 800, 20, 10
marked = round(cost * (1 + markup / 100))
sold = round(marked * (1 - discount / 100))
profit = sold - cost
profit_pct = profit * 100 / cost
assert (marked, sold, profit, profit_pct) == (960, 864, 64, 8.0)
ITEMS.append(item("math", "profit_loss", "medium",
    f"سعر شراء سلعة {ar(cost)} جنيهًا. أضاف التاجر {percent(markup)} على السعر وعلّق السعر الجديد، ثم باع بخصم {percent(discount)} من السعر المعلَّق. ما نسبة ربحه الحقيقية من سعر الشراء؟",
    percent(int(profit_pct)),
    [percent(10), percent(12), percent(markup)],
    [f"السعر المعلَّق {ar(cost)} × ١٫٢ = {ar(marked)} جنيهًا.",
     f"سعر البيع بعد الخصم {ar(marked)} × ٠٫٩ = {ar(sold)} جنيهًا.",
     f"الربح {ar(sold)} − {ar(cost)} = {ar(profit)} جنيهًا، أي {ar(profit)} ÷ {ar(cost)} = {percent(int(profit_pct))}."],
    [f"السعر المعلَّق {ar(marked)}", f"سعر البيع {ar(sold)}", f"الربح {ar(profit)}", f"النسبة {percent(int(profit_pct))}"],
    ["اعتبار الربح ٢٠٪ − ١٠٪ = ١٠٪", "حساب الخصم على سعر الشراء"],
    ans=2))

# --- simple interest ---------------------------------------------------------
principal, rate, years = 5000, 10, 3
interest = principal * rate * years // 100
assert interest == 1500
ITEMS.append(item("math", "simple_interest", "easy",
    f"أودع شخص {ar(principal)} جنيهًا في حساب بفائدة بسيطة {percent(rate)} سنويًا. كم مقدار الفائدة بعد {ar(years)} سنوات؟",
    f"{ar(interest)} جنيهًا",
    [f"{ar(500)} جنيهًا", f"{ar(150)} جنيهًا", f"{ar(principal)} جنيهًا"],
    [f"فائدة سنة واحدة {ar(principal)} × {ar(rate)}٪ = {ar(principal * rate // 100)} جنيهًا.",
     f"فائدة {ar(years)} سنوات {ar(principal * rate // 100)} × {ar(years)} = {ar(interest)} جنيهًا.",
     "الفائدة البسيطة تُحسب على المبلغ الأصلي كل سنة، لا على المبلغ المتراكم."],
    [f"فائدة السنة {ar(principal * rate // 100)}", f"الضرب في {ar(years)}", f"النتيجة {ar(interest)}"],
    ["حساب فائدة سنة واحدة ونسيان عدد السنوات", "حساب الفائدة المركبة بدلًا من البسيطة"],
    ans=1))

principal, rate, years = 12000, 5, 2
interest = principal * rate * years // 100
total = principal + interest
assert (interest, total) == (1200, 13200)
ITEMS.append(item("math", "simple_interest", "medium",
    f"اقترض شخص {ar(principal)} جنيهًا بفائدة بسيطة {percent(rate)} سنويًا لمدة {ar(years)} سنة. كم يُسدّد في نهاية المدة، أصلًا وفائدة؟",
    f"{ar(total)} جنيهًا",
    [f"{ar(12600)} جنيهًا", f"{ar(principal)} جنيهًا", f"{ar(14000)} جنيهًا"],
    [f"الفائدة السنوية {ar(principal)} × {ar(rate)}٪ = {ar(principal * rate // 100)} جنيهًا.",
     f"فائدة سنتين {ar(principal * rate // 100)} × {ar(years)} = {ar(interest)} جنيهًا.",
     f"المبلغ المسدَّد {ar(principal)} + {ar(interest)} = {ar(total)} جنيهًا."],
    [f"الفائدة السنوية {ar(principal * rate // 100)}", f"فائدة سنتين {ar(interest)}", f"الجمع مع الأصل {ar(total)}"],
    ["إرجاع الفائدة وحدها دون الأصل", "حساب الفائدة على سنة واحدة"],
    ans=3))

# --- mixtures ----------------------------------------------------------------
liters, conc = 40, 10
salt = liters * conc // 100
target = 8
final_volume = salt * 100 // target
added = final_volume - liters
assert (salt, final_volume, added) == (4, 50, 10)
ITEMS.append(item("math", "mixture", "medium",
    f"خزان فيه {ar(liters)} لترًا من محلول ملح تركيزه {percent(conc)}. كم لترًا من الماء النقي نضيف ليصبح التركيز {percent(target)}؟",
    f"{ar(added)} لترات",
    [f"{ar(5)} لترات", f"{ar(8)} لترات", f"{ar(12)} لترًا"],
    [f"كمية الملح {ar(liters)} × {ar(conc)}٪ = {ar(salt)} لترات، وتبقى ثابتة بعد إضافة الماء.",
     f"ليكون {ar(salt)} لترًا هو {percent(target)} من الحجم الجديد، يكون الحجم {ar(salt)} ÷ ٠٫٠٨ = {ar(final_volume)} لترًا.",
     f"الماء المضاف {ar(final_volume)} − {ar(liters)} = {ar(added)} لترات."],
    [f"الملح {ar(salt)} لترات ويبقى ثابتًا", f"الحجم الجديد المطلوب {ar(final_volume)} لترًا", f"الفرق {ar(added)} لترات"],
    ["خصم نسبة التركيز من الحجم مباشرة (٤٠ × ٢٪ = ٠٫٨ لتر)", "إضافة الماء دون إعادة حساب الحجم الكلي"],
    ans=0))

total_liters, milk_parts, water_parts = 20, 3, 1
unit = total_liters // (milk_parts + water_parts)
milk = unit * milk_parts
water = unit * water_parts
add = milk - water
assert (unit, milk, water, add) == (5, 15, 5, 10)
ITEMS.append(item("math", "mixture", "hard",
    f"وعاء فيه {ar(total_liters)} لترًا من خليط اللبن والماء بنسبة {ar(milk_parts)} : {ar(water_parts)}. كم لترًا من الماء نضيف ليصبح اللبن والماء متساويين؟",
    f"{ar(add)} لترات",
    [f"{ar(5)} لترات", f"{ar(15)} لترًا", f"{ar(total_liters)} لترًا"],
    [f"مجموع الأجزاء {ar(milk_parts + water_parts)}، وقيمة الجزء {ar(total_liters)} ÷ {ar(milk_parts + water_parts)} = {ar(unit)} لترات.",
     f"اللبن {ar(unit)} × {ar(milk_parts)} = {ar(milk)} لترًا، والماء {ar(unit)} × {ar(water_parts)} = {ar(water)} لترات.",
     f"ليتساوى المقداران يجب أن يصبح الماء {ar(milk)} لترًا، أي نضيف {ar(milk)} − {ar(water)} = {ar(add)} لترات."],
    [f"اللبن {ar(milk)} لترًا", f"الماء {ar(water)} لترات", f"الفرق المضاف {ar(add)} لترات"],
    ["إضافة كمية تجعل المجموع ٢٠ كما هو", "حساب النسبة ٣ : ١ على أنها ١٥ و٥ ثم إضافة ٥"],
    ans=1))

# --- sequences ---------------------------------------------------------------
seq = [3, 7, 11, 15, 19]
step = seq[1] - seq[0]
nxt = seq[-1] + step
assert (step, nxt) == (4, 23)
ITEMS.append(item("math", "sequence", "easy",
    f"ما العدد التالي في المتتالية: {ar(3)}، {ar(7)}، {ar(11)}، {ar(15)}، {ar(19)}، ...؟",
    ar(nxt),
    [ar(21), ar(24), ar(25)],
    [f"الفرق بين كل حدين متتاليين {ar(step)}، وهي متتالية حسابية.",
     f"الحد التالي {ar(seq[-1])} + {ar(step)} = {ar(nxt)}.",
     "الزيادة ثابتة، فلا يصح افتراض أن الفرق يتغير."],
    [f"الفرق الثابت {ar(step)}", f"إضافة الفرق إلى {ar(seq[-1])}", f"النتيجة {ar(nxt)}"],
    ["إضافة ٢ في الحد الأخير", "افتراض أن الفروق تتزايد"],
    ans=2))

seq = [2, 6, 18, 54]
ratio = seq[1] // seq[0]
nxt = seq[-1] * ratio
assert (ratio, nxt) == (3, 162)
ITEMS.append(item("math", "sequence", "medium",
    f"ما العدد التالي في المتتالية: {ar(2)}، {ar(6)}، {ar(18)}، {ar(54)}، ...؟",
    ar(nxt),
    [ar(108), ar(144), ar(216)],
    [f"كل حد يساوي الحد السابق مضروبًا في {ar(ratio)}: ٢×٣=٦، ٦×٣=١٨، ١٨×٣=٥٤.",
     f"الحد التالي {ar(seq[-1])} × {ar(ratio)} = {ar(nxt)}.",
     "المتتالية هندسية لا حسابية، فالفرق بين الحدود يتغير."],
    [f"النسبة الثابتة {ar(ratio)}", f"ضرب {ar(seq[-1])} في {ar(ratio)}", f"النتيجة {ar(nxt)}"],
    ["إضافة ٥٤ بدلًا من الضرب في ٣", "ضرب في ٢ بدلًا من ٣"],
    ans=0))

fib = [2, 3, 5, 8, 13, 21]
nxt = fib[-1] + fib[-2]
assert nxt == 34
ITEMS.append(item("math", "sequence", "hard",
    f"ما العدد التالي في المتتالية: {ar(2)}، {ar(3)}، {ar(5)}، {ar(8)}، {ar(13)}، {ar(21)}، ...؟",
    ar(nxt),
    [ar(29), ar(33), ar(35)],
    ["كل حد من الحد الثالث يساوي مجموع الحدين السابقين: ٢+٣=٥، ٣+٥=٨، ٥+٨=١٣، ٨+١٣=٢١.",
     f"الحد التالي {ar(21)} + {ar(13)} = {ar(nxt)}.",
     "القاعدة ليست فرقًا ثابتًا: الفروق ١، ٢، ٣، ٥، ٨ نفسها متغيرة."],
    ["كل حد مجموع الحدين السابقين", f"جمع {ar(21)} و{ar(13)}", f"النتيجة {ar(nxt)}"],
    ["إضافة الفرق الأخير (٨) مرة أخرى فيصبح ٢٩", "افتراض أن الفرق يتزايد بمقدار واحد دائمًا"],
    ans=3))

# --- ages --------------------------------------------------------------------
son = 12
father = 3 * son
assert father + 12 == 2 * (son + 12)
ITEMS.append(item("math", "age", "medium",
    f"عمر الأب الآن ثلاثة أمثال عمر ابنه، وبعد {ar(12)} سنة يصبح عمر الأب مثلي عمر الابن. كم عمر الابن الآن؟",
    f"{ar(son)} سنة",
    [f"{ar(10)} سنوات", f"{ar(14)} سنة", f"{ar(18)} سنة"],
    [f"نفرض عمر الابن الآن س، فيكون عمر الأب ٣س.",
     f"بعد {ar(12)} سنة: ٣س + {ar(12)} = ٢(س + {ar(12)}).",
     f"بحل المعادلة: ٣س + {ar(12)} = ٢س + {ar(24)}، إذن س = {ar(son)}، وعمر الأب {ar(father)}.",
     f"التحقق: بعد ١٢ سنة يصبح الابن {ar(son + 12)} والأب {ar(father + 12)}، أي الضعف."],
    ["فرض عمر الابن س والأب ٣س", "كتابة معادلة ما بعد ١٢ سنة", f"الحل س = {ar(son)}", "التحقق بالتعويض"],
    ["إضافة ١٢ إلى نسبة الأعمار بدلًا من الأعمار نفسها", "افتراض أن الفرق بين العمرين يتغير بمرور الوقت"],
    ans=1))

sum_now = 50
younger = (sum_now + 5 - 10) // 3
elder = sum_now - younger
assert (younger, elder) == (15, 35) and elder + 5 == 2 * (younger + 5)
ITEMS.append(item("math", "age", "hard",
    f"مجموع عمري أخوين الآن {ar(sum_now)} سنة. بعد {ar(5)} سنوات يصبح عمر الأكبر ضعف عمر الأصغر. كم عمر الأكبر الآن؟",
    f"{ar(elder)} سنة",
    [f"{ar(30)} سنة", f"{ar(32)} سنة", f"{ar(38)} سنة"],
    [f"نفرض عمر الأصغر ص، فيكون عمر الأكبر {ar(sum_now)} − ص.",
     f"بعد {ar(5)} سنوات: {ar(sum_now)} − ص + {ar(5)} = ٢(ص + {ar(5)}).",
     f"إذن {ar(sum_now + 5)} − ص = ٢ص + {ar(10)}، ومنها ٣ص = {ar(sum_now + 5 - 10)}، أي ص = {ar(younger)}.",
     f"عمر الأكبر الآن {ar(sum_now)} − {ar(younger)} = {ar(elder)} سنة، وبعد ٥ سنوات ٤٠ مقابل ٢٠ للأصغر."],
    ["فرض عمر الأصغر ص", "معادلة ما بعد ٥ سنوات", f"ص = {ar(younger)}", f"عمر الأكبر {ar(elder)}"],
    ["قسمة ٥٠ على ٢ مع تعديل بسيط", "إضافة ٥ إلى المجموع بدلًا من إضافتها إلى كل عمر"],
    ans=0))

# --- lcm and gcd -------------------------------------------------------------
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


period = lcm(6, 8)
assert period == 24
ITEMS.append(item("math", "lcm_gcd", "easy",
    f"يرن جرس كل {ar(6)} دقائق وجرس آخر كل {ar(8)} دقائق. رنّا معًا الآن. بعد كم دقيقة يرنان معًا مرة أخرى؟",
    f"{ar(period)} دقيقة",
    [f"{ar(14)} دقيقة", f"{ar(48)} دقيقة", f"{ar(12)} دقيقة"],
    [f"الزمن المطلوب هو أصغر عدد يقبل القسمة على {ar(6)} وعلى {ar(8)} معًا، أي المضاعف المشترك الأصغر.",
     "مضاعفات ٦: ٦، ١٢، ١٨، ٢٤. ومضاعفات ٨: ٨، ١٦، ٢٤. أول مشترك هو ٢٤.",
     f"إذن يرنان معًا بعد {ar(period)} دقيقة."],
    [f"المضاعف المشترك الأصغر لـ{ar(6)} و{ar(8)}", f"أول مضاعف مشترك {ar(period)}", "التحقق بجدول المضاعفات"],
    ["جمع العددين (٦ + ٨ = ١٤)", "ضرب العددين دون قسمة على القاسم المشترك"],
    ans=3))

period = lcm(4, lcm(6, 10))
assert period == 60
ITEMS.append(item("math", "lcm_gcd", "medium",
    f"ثلاثة أجراس ترن كل {ar(4)} و{ar(6)} و{ar(10)} دقائق على الترتيب، ورنّت معًا في الثامنة صباحًا. في أي ساعة ترن معًا مرة أخرى؟",
    "التاسعة صباحًا",
    ["الثامنة والربع صباحًا", "الثامنة والنصف صباحًا", "العاشرة صباحًا"],
    ["نحتاج أصغر عدد يقبل القسمة على ٤ و٦ و١٠ معًا.",
     f"المضاعف المشترك الأصغر لـ٤ و٦ هو ١٢، ولـ١٢ و١٠ هو {ar(period)}.",
     f"إذن ترن معًا بعد {ar(period)} دقيقة، أي في التاسعة صباحًا."],
    ["حساب المضاعف المشترك الأصغر للأعداد الثلاثة", f"النتيجة {ar(period)} دقيقة", "إضافة ٦٠ دقيقة إلى الثامنة"],
    ["اختيار ١٢٠ لأنه حاصل ضرب ٤ × ٦ × ١٠ مقسومًا خطأ", "جمع الأعداد (٢٠ دقيقة)"],
    ans=0))

a, b = 48, 18
g = gcd(a, b)
l = lcm(a, b)
assert (g, l) == (6, 144)
ITEMS.append(item("math", "lcm_gcd", "hard",
    f"لدينا لوحان طولاهما {ar(a)} سم و{ar(b)} سم. قُطعا إلى قطع متساوية الطول أكبر ما يمكن دون بقايا، ثم رُتّبت القطع في صف واحد. كم عدد القطع، وما طول القطعة؟",
    f"{ar(a // g + b // g)} قطعة طول كل منها {ar(g)} سم",
    [f"{ar(g)} قطعة طول كل منها {ar(l // g)} سم",
     f"{ar(a // g)} قطعة طول كل منها {ar(g)} سم",
     f"{ar(a // g + b // g)} قطعة طول كل منها {ar(g * 2)} سم"],
    [f"أكبر طول ممكن للقطعة هو القاسم المشترك الأكبر لـ{ar(a)} و{ar(b)}.",
     f"قواسم ٤٨ تشمل ١، ٢، ٣، ٤، ٦، ٨... وقواسم ١٨ تشمل ١، ٢، ٣، ٦، ٩، ١٨. الأكبر المشترك {ar(g)} سم.",
     f"عدد القطع {ar(a)} ÷ {ar(g)} + {ar(b)} ÷ {ar(g)} = {ar(a // g)} + {ar(b // g)} = {ar(a // g + b // g)} قطعة."],
    [f"القاسم المشترك الأكبر {ar(g)} سم", f"عدد قطع اللوح الأول {ar(a // g)}", f"عدد قطع اللوح الثاني {ar(b // g)}", f"المجموع {ar(a // g + b // g)} قطعة"],
    ["الخلط بين القاسم المشترك الأكبر والمضاعف المشترك الأصغر", "قسمة كل لوح على طول اللوح الآخر"],
    ans=1))

# --- area and perimeter ------------------------------------------------------
length, width = 12, 8
area = length * width
new_length = round(length * 1.25)
new_area = new_length * width
assert (area, new_length, new_area) == (96, 15, 120)
ITEMS.append(item("math", "area_perimeter", "medium",
    f"مستطيل طوله {ar(length)} سم وعرضه {ar(width)} سم. زاد الطول بنسبة {percent(25)} وبقي العرض كما هو. ما مساحته بعد الزيادة؟",
    f"{ar(new_area)} سم²",
    [f"{ar(area)} سم²", f"{ar(110)} سم²", f"{ar(128)} سم²"],
    [f"الطول الجديد {ar(length)} × ١٫٢٥ = {ar(new_length)} سم.",
     f"المساحة الجديدة {ar(new_length)} × {ar(width)} = {ar(new_area)} سم².",
     f"المساحة القديمة {ar(area)} سم²، والزيادة {percent(25)} في الطول وحدها ترفع المساحة بالنسبة نفسها."],
    [f"الطول الجديد {ar(new_length)} سم", "ضرب الطول في العرض", f"المساحة {ar(new_area)} سم²"],
    ["زيادة المساحة ٢٥٪ على ٩٦ بطريقة خاطئة فتصبح ١٢١", "إضافة ٢٥ سم² إلى المساحة القديمة"],
    ans=2))

side = 10
factor = 1.2
new_side = side * factor
area_ratio = (new_side ** 2) / (side ** 2)
growth = int(round((area_ratio - 1) * 100))
assert (new_side, growth) == (12, 44)
ITEMS.append(item("math", "area_perimeter", "hard",
    f"زاد طول ضلع مربع بنسبة {percent(20)}. بكم بالمئة تزيد مساحته؟",
    percent(growth),
    [percent(20), percent(40), percent(24)],
    ["إذا كان الضلع الأصلي ١٠، فالضلع الجديد ١٢.",
     "المساحة الأصلية ١٠٠، والجديدة ١٤٤.",
     f"الزيادة ٤٤ من ١٠٠، أي {percent(growth)}، لأن المساحة تتغير بمربع نسبة تغير الضلع (١٫٢ × ١٫٢ = ١٫٤٤)."],
    ["الضلع الجديد ١٢", "المساحة الجديدة ١٤٤", f"الزيادة النسبية {percent(growth)}"],
    ["اعتبار زيادة المساحة تساوي زيادة الضلع (٢٠٪)", "ضرب ٢٠ في ٢ دون إضافة الحد المربع فيصبح ٤٠"],
    ans=0))

# --- fractions ---------------------------------------------------------------
whole, num, den = 240, 3, 4
part = whole * num // den
assert part == 180
ITEMS.append(item("math", "fractions", "easy",
    f"في مكتبة {ar(whole)} كتابًا، ثلاثة أرباعها بالعربية والباقي بلغات أخرى. كم عدد الكتب العربية؟",
    f"{ar(part)} كتابًا",
    [f"{ar(60)} كتابًا", f"{ar(160)} كتابًا", f"{ar(200)} كتابًا"],
    [f"الكسر المطلوب ثلاثة أرباع، أي {ar(num)} ÷ {ar(den)}.",
     f"عدد الكتب العربية {ar(whole)} × ٣ ÷ ٤ = {ar(part)}.",
     f"الباقي بلغات أخرى {ar(whole - part)} كتابًا."],
    [f"تطبيق الكسر ٣/٤ على {ar(whole)}", f"النتيجة {ar(part)}"],
    ["حساب الربع (٦٠) بدلًا من ثلاثة أرباعه", "طرح الكسر من العدد بدلًا من ضربه فيه"],
    ans=2))

total = 600
first = total * 2 // 5
rest = total - first
second = rest // 3
left = rest - second
assert (first, rest, second, left) == (240, 360, 120, 240)
ITEMS.append(item("math", "fractions", "medium",
    f"أنفق شخص خُمسي ماله، ثم أنفق ثلث ما بقي، فتبقّى معه {ar(left)} جنيهًا. ما مقدار المال الأصلي؟",
    f"{ar(total)} جنيهًا",
    [f"{ar(480)} جنيهًا", f"{ar(720)} جنيهًا", f"{ar(540)} جنيهًا"],
    ["بعد إنفاق ٢/٥ يبقى ٣/٥ من المال.",
     "ثم أنفق ثلث الباقي، أي ١/٥ من المال الأصلي، فيتبقى ٢/٥ من المال.",
     f"إذا كان ٢/٥ من المال يساوي {ar(left)}، فالمال الأصلي {ar(left)} × ٥ ÷ ٢ = {ar(total)} جنيهًا."],
    ["الباقي ٣/٥ بعد الإنفاق الأول", "الإنفاق الثاني ١/٥ من الأصل", f"٢/٥ = {ar(left)} ومنه المبلغ {ar(total)}"],
    ["حساب ١/٣ من المبلغ الأصلي لا من الباقي", "افتراض أن المتبقي ثلث المال"],
    ans=3))

# --- unit conversion ---------------------------------------------------------
kmh = 90
mps = kmh * 1000 // 3600
assert mps == 25
ITEMS.append(item("math", "unit_conversion", "easy",
    f"تسير سيارة بسرعة {ar(kmh)} كم/س. ما هذه السرعة بالمتر في الثانية؟",
    f"{ar(mps)} م/ث",
    [f"{ar(32)} م/ث", f"{ar(18)} م/ث", f"{ar(36)} م/ث"],
    ["الكيلومتر ألف متر، والساعة ٣٦٠٠ ثانية.",
     f"التحويل: {ar(kmh)} × ١٠٠٠ ÷ ٣٦٠٠ = {ar(mps)} م/ث.",
     "القسمة على ٣٫٦ هي الطريقة المختصرة نفسها."],
    ["التحويل من كم إلى م", "القسمة على عدد الثواني في الساعة", f"النتيجة {ar(mps)} م/ث"],
    ["ضرب الرقم في ١٠٠٠ دون قسمة على ٣٦٠٠", "قسمة الرقم على ٦٠ فقط"],
    ans=0))

liters = 2.5
ml = int(liters * 1000)
assert ml == 2500
ITEMS.append(item("math", "unit_conversion", "medium",
    f"زجاجة سعتها {ar(liters)} لترًا. ما سعتها بالمليلتر؟",
    f"{ar(ml)} مليلتر",
    [f"{ar(250)} مليلتر", f"{ar(25000)} مليلتر", f"{ar(500)} مليلتر"],
    [f"اللتر ألف مليلتر، إذن {ar(liters)} × ١٠٠٠ = {ar(ml)} مليلتر.",
     "التحويل هنا ضرب فقط، لأن الوحدة المطلوبة أصغر."],
    ["الضرب في ١٠٠٠", f"النتيجة {ar(ml)} مليلتر"],
    ["الضرب في ١٠٠ بدلًا من ١٠٠٠", "القسمة بدلًا من الضرب"],
    ans=1))

hours = 3.5
minutes = int(hours * 60)
assert minutes == 210
ITEMS.append(item("math", "unit_conversion", "medium",
    f"استغرق عمل {ar(hours)} ساعات. ما مدته بالدقائق؟",
    f"{ar(minutes)} دقيقة",
    [f"{ar(350)} دقيقة", f"{ar(180)} دقيقة", f"{ar(240)} دقيقة"],
    [f"الساعة ٦٠ دقيقة، إذن {ar(hours)} × ٦٠ = {ar(minutes)} دقيقة.",
     f"التحقق: ٣ ساعات = ١٨٠ دقيقة، ونصف ساعة = ٣٠، والمجموع {ar(minutes)}."],
    ["الضرب في ٦٠", f"النتيجة {ar(minutes)} دقيقة"],
    ["قراءة ٣٫٥ على أنها ٣ ساعات و٥ دقائق", "ضرب في ١٠٠"],
    ans=2))

# --- remainders --------------------------------------------------------------
dividend, divisor = 100, 7
quotient, remainder = divmod(dividend, divisor)
assert (quotient, remainder) == (14, 2)
ITEMS.append(item("math", "remainder", "easy",
    f"قُسّم {ar(dividend)} على {ar(divisor)} قسمة إقليدية. ما الباقي؟",
    ar(remainder),
    [ar(3), ar(4), ar(1)],
    [f"أكبر مضاعف لـ{ar(divisor)} لا يتجاوز {ar(dividend)} هو {ar(divisor * quotient)}.",
     f"الباقي {ar(dividend)} − {ar(divisor * quotient)} = {ar(remainder)}.",
     f"التحقق: {ar(divisor)} × {ar(quotient)} + {ar(remainder)} = {ar(dividend)}."],
    [f"حاصل القسمة {ar(quotient)}", f"الباقي {ar(remainder)}", "التحقق بالضرب والجمع"],
    ["أخذ الجزء العشري من القسمة كباقي", "اختيار ٣ لأن ١٠٠ قريب من ٩٨"],
    ans=0))

x = 18
assert x % 5 == 3 and x % 7 == 4
ITEMS.append(item("math", "remainder", "hard",
    f"عدد صحيح موجب إذا قُسم على {ar(5)} كان الباقي {ar(3)}، وإذا قُسم على {ar(7)} كان الباقي {ar(4)}. ما أصغر عدد يحقق الشرطين؟",
    ar(x),
    [ar(13), ar(23), ar(33)],
    [f"الأعداد التي باقيها {ar(3)} عند القسمة على ٥ هي: ٣، ٨، ١٣، ١٨، ٢٣، ٢٨، ٣٣...",
     "نفحص كلًّا منها على القسمة بـ٧: ١٣ باقيها ٦، و٢٣ باقيها ٢، و٣٣ باقيها ٥.",
     f"العدد {ar(x)} باقيه على ٧ هو {ar(x % 7)}، وهو أصغر عدد يحقق الشرطين."],
    ["سرد الأعداد التي تحقق الشرط الأول", "فحص كل عدد على القسمة بـ٧", f"أول عدد ينجح هو {ar(x)}"],
    ["أخذ ١٣ لأنه يحقق الشرط الأول فقط", "جمع ٣ و٤ ثم إضافة ٥ و٧"],
    ans=1))

# --- compound percentages ----------------------------------------------------
base = 5000
first = int(base * 0.30)
second = int(first * 0.20)
assert (first, second) == (1500, 300)
ITEMS.append(item("math", "percentage_of_total", "medium",
    f"في شركة {ar(base)} موظف، وعدد قسم الهندسة {ar(first)} موظفًا. إذا كان {percent(20)} من مهندسي القسم يعملون عن بُعد، فكم عددهم؟",
    ar(second),
    [ar(150), ar(500), ar(750)],
    [f"عدد مهندسي القسم معطى: {ar(first)} موظفًا.",
     f"العمل عن بُعد {percent(20)} من {ar(first)} = {ar(first)} × ٠٫٢ = {ar(second)}.",
     "النسبة الثانية تُحسب على عدد القسم لا على مجموع الموظفين."],
    [f"عدد القسم {ar(first)}", f"تطبيق {percent(20)} عليه", f"النتيجة {ar(second)}"],
    [f"حساب {percent(20)} من {ar(base)} مباشرة فيصبح ١٠٠٠", "جمع النسبتين إلى ٥٠٪"],
    ans=3))

principal, rate = 1000, 10
amount = principal
for _ in range(2):
    amount = int(round(amount * (1 + rate / 100)))
interest = amount - principal
assert (amount, interest) == (1210, 210)
ITEMS.append(item("math", "compound_interest", "medium",
    f"استثمر شخص {ar(principal)} جنيهًا بفائدة مركبة {percent(rate)} سنويًا تُضاف إلى الأصل في نهاية كل سنة. كم يصبح المبلغ بعد سنتين؟",
    f"{ar(amount)} جنيهًا",
    [f"{ar(1200)} جنيهًا", f"{ar(1100)} جنيهًا", f"{ar(1220)} جنيهًا"],
    [f"بعد السنة الأولى: {ar(principal)} × ١٫١ = {ar(int(round(principal * 1.1)))} جنيهًا.",
     f"في السنة الثانية تُحسب الفائدة على {ar(int(round(principal * 1.1)))} لا على {ar(principal)}: {ar(int(round(principal * 1.1)))} × ١٫١ = {ar(amount)}.",
     f"إجمالي الفائدة {ar(interest)} جنيهًا، أي أكثر من {ar(principal * rate * 2 // 100)} التي تعطيها الفائدة البسيطة."],
    [f"مبلغ السنة الأولى {ar(int(round(principal * 1.1)))}", "حساب الفائدة على المبلغ المتراكم", f"المبلغ النهائي {ar(amount)}"],
    ["حساب الفائدة البسيطة (١٢٠٠)", "إضافة ١٠٪ مرة واحدة فقط"],
    ans=2))

principal, rate, years = 5000, 4, 2
amount = principal
for _ in range(years):
    amount = int(round(amount * (1 + rate / 100)))
simple_total = principal + principal * rate * years // 100
diff = amount - simple_total
assert (amount, simple_total, diff) == (5408, 5400, 8)
ITEMS.append(item("math", "compound_interest", "hard",
    f"أودع شخص {ar(principal)} جنيهًا بفائدة مركبة {percent(rate)} سنويًا لمدة {ar(years)} سنة. بكم يزيد المبلغ على ما كان يصبح عليه بفائدة بسيطة؟",
    f"{ar(diff)} جنيهات",
    [f"لا فرق بين الطريقتين", f"{ar(16)} جنيهًا", f"{ar(400)} جنيهًا"],
    [f"بالفائدة البسيطة: {ar(principal)} + {ar(principal)} × {percent(rate)} × {ar(years)} = {ar(simple_total)} جنيهًا.",
     f"بالفائدة المركبة: السنة الأولى {ar(int(round(principal * 1.04)))}، والثانية {ar(int(round(principal * 1.04)))} × ١٫٠٤ = {ar(amount)} جنيهًا.",
     f"الفرق {ar(amount)} − {ar(simple_total)} = {ar(diff)} جنيهات، وهي فائدة فائدة السنة الأولى."],
    [f"المبلغ بالفائدة البسيطة {ar(simple_total)}", f"المبلغ بالفائدة المركبة {ar(amount)}", f"الفرق {ar(diff)} جنيهات"],
    ["الاكتفاء بحساب الفائدة البسيطة", "حساب الفرق بين النسبتين بدلًا من المبلغين"],
    ans=0))

# --- alligation --------------------------------------------------------------
total_volume, high, low, target = 40, 30, 10, 20
high_part = total_volume * (target - low) // (high - low)
assert high_part == 20
ITEMS.append(item("math", "mixture", "medium",
    f"نريد تحضير {ar(total_volume)} لترًا من محلول تركيزه {percent(target)} بخلط محلول {percent(high)} ومحلول {percent(low)}. كم لترًا نأخذ من المحلول الأعلى تركيزًا؟",
    f"{ar(high_part)} لترًا",
    [f"{ar(10)} لترات", f"{ar(30)} لترًا", f"{ar(25)} لترًا"],
    [f"نفرض كمية المحلول الأعلى س، وكمية الأدنى {ar(total_volume)} − س.",
     f"المادة المذابة: ٠٫٣س + ٠٫١({ar(total_volume)} − س) = ٠٫٢ × {ar(total_volume)}.",
     f"إذن ٠٫٢س + ٤ = ٨، ومنها س = {ar(high_part)} لترًا، وكمية المحلول الأدنى {ar(total_volume - high_part)} لترًا.",
     "التركيز المطلوب في المنتصف تمامًا بين التركيزين، فتُخلط الكميتان بالتساوي."],
    ["فرض كمية المحلول الأعلى س", "معادلة المادة المذابة", f"الحل س = {ar(high_part)} لترًا"],
    ["قسمة الحجم على ٣ لأن التركيز ٣٠٪", "أخذ كل الكمية من المحلول الأعلى"],
    ans=1))

liters_high, high, low, target = 10, 40, 10, 25
x = (target * liters_high - high * liters_high) // (low - target)
assert x == 10
ITEMS.append(item("math", "mixture", "hard",
    f"لدينا {ar(liters_high)} لترات من محلول تركيزه {percent(high)}. كم لترًا من محلول تركيزه {percent(low)} نضيف ليصبح التركيز {percent(target)}؟",
    f"{ar(x)} لترات",
    [f"{ar(5)} لترات", f"{ar(15)} لترًا", f"{ar(20)} لترًا"],
    [f"المادة المذابة في المحلول الأول {ar(liters_high)} × ٠٫٤ = {ar(liters_high * high // 100)} لترات.",
     f"بعد إضافة س لترًا: {ar(liters_high * high // 100)} + ٠٫١س = ٠٫٢٥({ar(liters_high)} + س).",
     f"بحل المعادلة: {ar(liters_high * high // 100)} + ٠٫١س = ٢٫٥ + ٠٫٢٥س، ومنها ٠٫١٥س = ١٫٥، إذن س = {ar(x)} لترات.",
     f"التحقق: المادة المذابة {ar(liters_high * high // 100 + x * low // 100)} لترات في {ar(liters_high + x)} لترًا، أي ٢٥٪."],
    ["حساب المادة المذابة في المحلول الأول", "كتابة معادلة التركيز بعد الإضافة", f"الحل س = {ar(x)} لترات", "التحقق بالتركيز النهائي"],
    ["أخذ الفرق بين التركيزين (١٥) كلترات", "إضافة كمية تجعل التركيزين متساويين"],
    ans=2))

# --- pipes -------------------------------------------------------------------
fill_a, fill_b = 6, 3
together = 1 / (1 / fill_a + 1 / fill_b)
assert abs(together - 2) < 1e-9
ITEMS.append(item("math", "work_rate", "medium",
    f"صنبور يملأ حوضًا في {ar(fill_a)} ساعات، وآخر يملأه في {ar(fill_b)} ساعات. إذا فُتحا معًا، في كم ساعة يمتلئ الحوض؟",
    f"ساعتان",
    [f"{ar(4.5)} ساعات", f"{ar(9)} ساعات", f"{ar(1.5)} ساعة"],
    [f"معدل الأول ١/{ar(fill_a)} حوض في الساعة، ومعدل الثاني ١/{ar(fill_b)}.",
     "معًا: ١/٦ + ١/٣ = ١/٦ + ٢/٦ = ٣/٦ = ١/٢ حوض في الساعة.",
     "إذن يمتلئ الحوض في ساعتين."],
    ["معدل الصنبور الأول ١/٦", "معدل الثاني ١/٣", "المجموع ١/٢", "الزمن ساعتان"],
    ["أخذ متوسط الزمنين (٦ + ٣) ÷ ٢ = ٤٫٥", "طرح المعدلين"],
    ans=0))

fill, drain = 4, 12
together = 1 / (1 / fill - 1 / drain)
assert abs(together - 6) < 1e-9
ITEMS.append(item("math", "work_rate", "hard",
    f"صنبور يملأ خزانًا في {ar(fill)} ساعات، ومخرج يصرف ما فيه في {ar(drain)} ساعة. إذا كان الخزان فارغًا وفُتح الصنبور والمخرج معًا، في كم ساعة يمتلئ؟",
    f"{ar(int(round(together)))} ساعات",
    [f"{ar(3)} ساعات", f"{ar(8)} ساعات", f"{ar(16)} ساعة"],
    [f"معدل الملء ١/{ar(fill)} خزان في الساعة، ومعدل الصرف ١/{ar(drain)}.",
     "المعدل الصافي ١/٤ − ١/١٢ = ٣/١٢ − ١/١٢ = ٢/١٢ = ١/٦ خزان في الساعة.",
     f"إذن يمتلئ في {ar(int(round(together)))} ساعات، وهو أطول من زمن الملء وحده لأن المخرج يعمل ضده."],
    ["معدل الملء ١/٤", "معدل الصرف ١/١٢", "الطرح يعطي ١/٦", "الزمن ٦ ساعات"],
    ["جمع المعدلين فيصبح الزمن ٣ ساعات", "أخذ زمن الملء كما هو (٤ ساعات)"],
    ans=1))

# --- head start --------------------------------------------------------------
lead_speed, chase_speed, delay = 60, 90, 2
lead = lead_speed * delay
closing = chase_speed - lead_speed
catch = lead // closing
assert (lead, closing, catch) == (120, 30, 4)
ITEMS.append(item("math", "speed_distance", "hard",
    f"انطلقت شاحنة بسرعة {ar(lead_speed)} كم/س. بعد {ar(delay)} ساعتين انطلقت سيارة من المكان نفسه في الاتجاه نفسه بسرعة {ar(chase_speed)} كم/س. بعد كم ساعة من انطلاق السيارة تلحق بالشاحنة؟",
    f"{ar(catch)} ساعات",
    [f"{ar(2)} ساعتين", f"{ar(6)} ساعات", f"{ar(3)} ساعات"],
    [f"عند انطلاق السيارة تكون الشاحنة قد قطعت {ar(lead_speed)} × {ar(delay)} = {ar(lead)} كم.",
     f"السيارة تقلّص المسافة بسرعة {ar(chase_speed)} − {ar(lead_speed)} = {ar(closing)} كم/س.",
     f"زمن اللحاق {ar(lead)} ÷ {ar(closing)} = {ar(catch)} ساعات، وتكون قد قطعت ٣٦٠ كم مثل الشاحنة."],
    [f"مسافة التقدم {ar(lead)} كم", f"سرعة التقارب {ar(closing)} كم/س", f"زمن اللحاق {ar(catch)} ساعات"],
    ["قسمة المسافة على سرعة السيارة (١٢٠ ÷ ٩٠)", "حساب الزمن من انطلاق الشاحنة (٦ ساعات)"],
    ans=3))

# --- consecutive averages ----------------------------------------------------
middle, count = 20, 5
largest = middle + (count - 1) // 2
total_sum = middle * count
assert (largest, total_sum) == (22, 100)
ITEMS.append(item("math", "average", "easy",
    f"متوسط {ar(count)} أعداد صحيحة متتالية يساوي {ar(middle)}. ما أكبر هذه الأعداد؟",
    ar(largest),
    [ar(24), ar(21), ar(25)],
    [f"في الأعداد المتتالية يكون المتوسط هو العدد الأوسط نفسه، أي {ar(middle)}.",
     f"الأعداد: ١٨، ١٩، ٢٠، ٢١، ٢٢، وأكبرها {ar(largest)}.",
     f"التحقق: مجموعها {ar(total_sum)}، وقسمته على {ar(count)} تعطي {ar(middle)}."],
    [f"العدد الأوسط {ar(middle)}", "توزيع الأعداد حوله", f"الأكبر {ar(largest)}"],
    ["اعتبار المتوسط هو أكبر عدد", "إضافة ٥ إلى المتوسط بدلًا من ٢"],
    ans=2))

middle, count = 30, 7
largest = middle + (count - 1) // 2
smallest_three = (middle - 3) + (middle - 2) + (middle - 1)
assert (largest, middle * count, smallest_three) == (33, 210, 84)
ITEMS.append(item("math", "average", "hard",
    f"متوسط {ar(count)} أعداد صحيحة متتالية يساوي {ar(middle)}. ما مجموع أصغر ثلاثة منها؟",
    ar(smallest_three),
    [ar(90), ar(96), ar(99)],
    [f"المتوسط في المتتالية المتصلة هو العدد الأوسط، أي {ar(middle)}.",
     "الأعداد: ٢٧، ٢٨، ٢٩، ٣٠، ٣١، ٣٢، ٣٣.",
     f"أصغر ثلاثة: ٢٧ + ٢٨ + ٢٩ = {ar(smallest_three)}."],
    [f"العدد الأوسط {ar(middle)}", "كتابة الأعداد السبعة", "جمع أصغر ثلاثة"],
    ["جمع أكبر ثلاثة (٩٦)", "قسمة المجموع الكلي على ٣"],
    ans=0))

# --- price comparison --------------------------------------------------------
p1_kg, p1_price = 3, 45
p2_kg, p2_price = 5, 70
unit1, unit2 = p1_price / p1_kg, p2_price / p2_kg
diff = int(round(unit1 - unit2))
assert (unit1, unit2, diff) == (15.0, 14.0, 1)
ITEMS.append(item("math", "unit_price", "medium",
    f"عرض أول: {ar(p1_kg)} كيلوغرامات بـ{ar(p1_price)} جنيهًا. عرض ثانٍ: {ar(p2_kg)} كيلوغرامات بـ{ar(p2_price)} جنيهًا. كم يوفّر المشتري في ثمن الكيلوغرام إذا اختار العرض الأرخص؟",
    f"{ar(diff)} جنيه في الكيلوغرام",
    [f"{ar(2)} جنيهان في الكيلوغرام", "لا فرق بين العرضين", f"{ar(5)} جنيهات في الكيلوغرام"],
    [f"سعر الكيلوغرام في العرض الأول {ar(p1_price)} ÷ {ar(p1_kg)} = {ar(unit1)} جنيهًا.",
     f"وفي العرض الثاني {ar(p2_price)} ÷ {ar(p2_kg)} = {ar(unit2)} جنيهًا.",
     f"الفرق {ar(diff)} جنيه في الكيلوغرام لصالح العرض الثاني، رغم أن سعره الكلي أعلى."],
    ["سعر الكيلوغرام في العرض الأول", "سعر الكيلوغرام في العرض الثاني", f"الفرق {ar(diff)} جنيه"],
    ["مقارنة السعرين الكليين مباشرة (٤٥ أصغر من ٧٠)", "مقارنة الكميتين دون حساب سعر الوحدة"],
    ans=1))

# --- discount then tax -------------------------------------------------------
price, discount, tax = 500, 20, 14
after_discount = round(price * (1 - discount / 100))
final_price = round(after_discount * (1 + tax / 100))
assert (after_discount, final_price) == (400, 456)
ITEMS.append(item("math", "percentage_change", "hard",
    f"سعر سلعة {ar(price)} جنيهًا قبل الضريبة. طُبِّق خصم {percent(discount)}، ثم أُضيفت ضريبة {percent(tax)} على السعر بعد الخصم. ما السعر النهائي؟",
    f"{ar(final_price)} جنيهًا",
    [f"{ar(420)} جنيهًا", f"{ar(480)} جنيهًا", f"{ar(450)} جنيهًا"],
    [f"بعد الخصم {ar(price)} × ٠٫٨ = {ar(after_discount)} جنيهًا.",
     f"الضريبة {percent(tax)} تُحسب على {ar(after_discount)}: {ar(after_discount)} × ١٫١٤ = {ar(final_price)} جنيهًا.",
     "لو حُسبت الضريبة على السعر الأصلي ثم طُبِّق الخصم لاختلف الناتج، فترتيب العمليتين مهم."],
    [f"السعر بعد الخصم {ar(after_discount)}", "حساب الضريبة على السعر بعد الخصم", f"السعر النهائي {ar(final_price)}"],
    ["حساب الضريبة على السعر الأصلي (٥٧٠) ثم خصمها", "طرح ٢٠٪ ثم ١٤٪ من السعر الأصلي فيصبح ٣٣٠"],
    ans=2))

# --- percentage recovery -----------------------------------------------------
rise = 25
recovery = int(round(100 * rise / (100 + rise)))
assert recovery == 20
ITEMS.append(item("math", "percentage_change", "hard",
    f"زاد سعر سلعة بنسبة {percent(rise)}. بكم بالمئة يجب أن ينخفض السعر الجديد ليعود إلى سعره الأول؟",
    percent(recovery),
    [percent(25), percent(30), percent(15)],
    ["إذا كان السعر الأول ١٠٠، فبعد الزيادة يصبح ١٢٥.",
     f"العودة إلى ١٠٠ تعني خفض ٢٥ من ١٢٥، أي ٢٥ ÷ ١٢٥ = ٠٫٢ = {percent(recovery)}.",
     "النسبة الثانية تُحسب على الأساس الجديد ١٢٥ لا على ١٠٠، لذلك لا تساوي نسبة الزيادة."],
    ["السعر الأول ١٠٠ والسعر بعد الزيادة ١٢٥", "حساب الخفض من ١٢٥", f"النسبة {percent(recovery)}"],
    ["افتراض أن نسبة الخفض تساوي نسبة الزيادة", "حساب ٢٥ من ١٠٠ بدلًا من ١٢٥"],
    ans=0))

# --- volume and area ---------------------------------------------------------
side = 3
volume = side ** 3
assert volume == 27
ITEMS.append(item("math", "volume", "easy",
    f"مكعب طول حرفه {ar(side)} سم. ما حجمه؟",
    f"{ar(volume)} سم³",
    [f"{ar(9)} سم³", f"{ar(18)} سم³", f"{ar(54)} سم³"],
    [f"حجم المكعب = طول الحرف مرفوعًا للأس ثلاثة: {ar(side)} × {ar(side)} × {ar(side)}.",
     f"إذن الحجم {ar(volume)} سم³، وليس مساحة الوجه ({ar(side * side)})."],
    ["تكعيب طول الحرف", f"النتيجة {ar(volume)} سم³"],
    ["حساب مساحة الوجه (٩) باعتبارها الحجم", "ضرب الحرف في ٦ كما في مساحة السطح"],
    ans=3))

length, width, height = 10, 5, 4
volume = length * width * height
assert volume == 200
ITEMS.append(item("math", "volume", "medium",
    f"صندوق أبعاده {ar(length)} سم × {ar(width)} سم × {ar(height)} سم. ما حجمه؟",
    f"{ar(volume)} سم³",
    [f"{ar(100)} سم³", f"{ar(40)} سم³", f"{ar(250)} سم³"],
    [f"الحجم = الطول × العرض × الارتفاع = {ar(length)} × {ar(width)} × {ar(height)}.",
     f"النتيجة {ar(volume)} سم³."],
    ["ضرب الأبعاد الثلاثة", f"النتيجة {ar(volume)} سم³"],
    ["ضرب بعدين فقط (مساحة القاعدة)", "جمع الأبعاد بدلًا من ضربها"],
    ans=1))

base, height = 12, 5
area = base * height // 2
assert area == 30
ITEMS.append(item("math", "area_perimeter", "medium",
    f"مثلث طول قاعدته {ar(base)} سم وارتفاعه {ar(height)} سم. ما مساحته؟",
    f"{ar(area)} سم²",
    [f"{ar(60)} سم²", f"{ar(17)} سم²", f"{ar(34)} سم²"],
    [f"مساحة المثلث نصف حاصل ضرب القاعدة في الارتفاع: ({ar(base)} × {ar(height)}) ÷ ٢.",
     f"النتيجة {ar(area)} سم²، أي نصف مساحة مستطيل بالأبعاد نفسها."],
    ["حاصل ضرب القاعدة في الارتفاع", "القسمة على ٢", f"النتيجة {ar(area)} سم²"],
    ["نسيان القسمة على ٢ (٦٠)", "جمع القاعدة والارتفاع"],
    ans=2))

perimeter = 56
ratio_a, ratio_b = 3, 4
side_a = perimeter * ratio_a // (2 * (ratio_a + ratio_b))
side_b = perimeter * ratio_b // (2 * (ratio_a + ratio_b))
area = side_a * side_b
assert (side_a, side_b, area) == (12, 16, 192)
ITEMS.append(item("math", "area_perimeter", "hard",
    f"مستطيل محيطه {ar(perimeter)} سم، والنسبة بين طوله وعرضه {ar(ratio_a)} : {ar(ratio_b)}. ما مساحته؟",
    f"{ar(area)} سم²",
    [f"{ar(168)} سم²", f"{ar(210)} سم²", f"{ar(144)} سم²"],
    [f"نصف المحيط {ar(perimeter)} ÷ ٢ = {ar(perimeter // 2)} سم، وهو مجموع الطول والعرض.",
     f"مجموع الأجزاء {ar(ratio_a + ratio_b)}، وقيمة الجزء {ar(perimeter // 2)} ÷ {ar(ratio_a + ratio_b)} = {ar((perimeter // 2) // (ratio_a + ratio_b))} سم.",
     f"العرض {ar(side_a)} سم والطول {ar(side_b)} سم، والمساحة {ar(side_a)} × {ar(side_b)} = {ar(area)} سم²."],
    [f"نصف المحيط {ar(perimeter // 2)}", f"قيمة الجزء {ar((perimeter // 2) // (ratio_a + ratio_b))} سم", f"البعدان {ar(side_a)} و{ar(side_b)}", f"المساحة {ar(area)}"],
    ["استخدام المحيط كاملًا بدلًا من نصفه", "ضرب النسبة في المحيط مباشرة"],
    ans=3))

# --- profit and loss, more ---------------------------------------------------
cost_each, bought = 20, 50
sold_full, sold_sale = 40, 10
price_full, price_sale = 25, 15
cost_total = cost_each * bought
revenue = sold_full * price_full + sold_sale * price_sale
profit = revenue - cost_total
profit_pct = profit * 100 // cost_total
assert (cost_total, revenue, profit, profit_pct) == (1000, 1150, 150, 15)
ITEMS.append(item("math", "profit_loss", "medium",
    f"اشترى تاجر {ar(bought)} قطعة بسعر {ar(cost_each)} جنيهًا للقطعة. باع {ar(sold_full)} قطعة بـ{ar(price_full)} جنيهًا للقطعة، والباقي بـ{ar(price_sale)} جنيهًا للقطعة. ما نسبة ربحه من إجمالي التكلفة؟",
    percent(profit_pct),
    [percent(25), percent(10), percent(20)],
    [f"التكلفة الكلية {ar(bought)} × {ar(cost_each)} = {ar(cost_total)} جنيهًا.",
     f"الإيراد {ar(sold_full)} × {ar(price_full)} + {ar(sold_sale)} × {ar(price_sale)} = {ar(sold_full * price_full)} + {ar(sold_sale * price_sale)} = {ar(revenue)} جنيهًا.",
     f"الربح {ar(revenue)} − {ar(cost_total)} = {ar(profit)} جنيهًا، أي {percent(profit_pct)} من التكلفة."],
    [f"التكلفة {ar(cost_total)}", f"الإيراد {ar(revenue)}", f"الربح {ar(profit)}", f"النسبة {percent(profit_pct)}"],
    ["حساب الربح على القطع المباعة بالسعر الكامل وحدها (٢٥٪)", "إهمال القطع التي بيعت بسعر أقل"],
    ans=0))

cost, sold = 250, 200
loss = cost - sold
loss_pct = loss * 100 // cost
assert (loss, loss_pct) == (50, 20)
ITEMS.append(item("math", "profit_loss", "easy",
    f"اشترى شخص جهازًا بـ{ar(cost)} جنيهًا وباعه بـ{ar(sold)} جنيهًا. ما نسبة الخسارة من سعر الشراء؟",
    percent(loss_pct),
    [percent(25), percent(50), percent(30)],
    [f"الخسارة {ar(cost)} − {ar(sold)} = {ar(loss)} جنيهًا.",
     f"النسبة تُحسب على سعر الشراء: {ar(loss)} ÷ {ar(cost)} = {percent(loss_pct)}.",
     "حساب الخسارة كنسبة من سعر البيع (٢٥٪) خطأ لأن الأساس مختلف."],
    [f"الخسارة {ar(loss)} جنيهًا", f"القسمة على {ar(cost)}", f"النسبة {percent(loss_pct)}"],
    ["حساب الخسارة كنسبة من سعر البيع", "اعتبار الخسارة ٥٠ جنيهًا نسبة ٥٠٪"],
    ans=1))

# --- efficiency --------------------------------------------------------------
b_rate = 1 / 30
a_rate = 1.5 * b_rate
together = 1 / (a_rate + b_rate)
assert abs(together - 12) < 1e-9
ITEMS.append(item("math", "work_rate", "hard",
    f"عاملان ينجزان عملًا معًا في {ar(12)} يومًا. إذا كان الأول أكثر إنتاجية من الثاني بمقدار النصف، في كم يوم ينجز الثاني العمل وحده؟",
    f"{ar(30)} يومًا",
    [f"{ar(18)} يومًا", f"{ar(24)} يومًا", f"{ar(36)} يومًا"],
    ["نفرض معدل الثاني ب، فيكون معدل الأول ١٫٥ب.",
     "معًا: ١٫٥ب + ب = ٢٫٥ب = ١/١٢ من العمل يوميًا.",
     "إذن ب = ١/٣٠، أي أن الثاني ينجز العمل وحده في ٣٠ يومًا، والأول في ٢٠ يومًا."],
    ["فرض معدل الثاني ب والأول ١٫٥ب", "جمع المعدلين ومساواتهما بـ١/١٢", "الحل ب = ١/٣٠", "زمن الثاني ٣٠ يومًا"],
    ["قسمة ١٢ على ١٫٥ فيصبح ٨ أيام", "افتراض أن المعدلين متساويان فيكون كل واحد ٢٤ يومًا"],
    ans=2))

# --- more sequences ----------------------------------------------------------
seq = [1, 2, 4, 7, 11, 16]
diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
nxt = seq[-1] + (diffs[-1] + 1)
assert diffs == [1, 2, 3, 4, 5] and nxt == 22
ITEMS.append(item("math", "sequence", "medium",
    f"ما العدد التالي في المتتالية: {ar(1)}، {ar(2)}، {ar(4)}، {ar(7)}، {ar(11)}، {ar(16)}، ...؟",
    ar(nxt),
    [ar(21), ar(23), ar(20)],
    ["الفروق بين الحدود ١، ٢، ٣، ٤، ٥، أي أنها تتزايد بمقدار واحد.",
     f"الفرق التالي ٦، والحد التالي {ar(16)} + ٦ = {ar(nxt)}.",
     "ليست متتالية حسابية، فالفرق نفسه متغير."],
    ["حساب الفروق المتتالية", "الفرق التالي ٦", f"الحد التالي {ar(nxt)}"],
    ["إضافة ٥ مرة أخرى فيصبح ٢١", "افتراض أن الفرق ثابت"],
    ans=0))

nxt = 36
assert [i ** 2 for i in range(1, 7)][-1] == nxt
ITEMS.append(item("math", "sequence", "medium",
    f"ما العدد التالي في المتتالية: {ar(1)}، {ar(4)}، {ar(9)}، {ar(16)}، {ar(25)}، ...؟",
    ar(nxt),
    [ar(30), ar(35), ar(49)],
    ["كل حد هو مربع رتبته: ١²، ٢²، ٣²، ٤²، ٥².",
     f"الحد التالي ٦² = {ar(nxt)}.",
     "الفروق ٣، ٥، ٧، ٩ تتزايد بمقدار ٢، وهي إشارة إلى المربعات."],
    ["التعرف على المربعات", f"مربع العدد السادس {ar(nxt)}"],
    ["إضافة ٩ إلى ٢٥ فيصبح ٣٤", "ضرب ٢٥ في ٢ فيصبح ٥٠"],
    ans=1))

# --- work with machines ------------------------------------------------------
hours_one = 6
hours_two = hours_one // 2
assert hours_two == 3
ITEMS.append(item("math", "work_rate", "easy",
    f"آلة تنتج طلبية في {ar(hours_one)} ساعات. إذا استُخدمت آلتان بالطاقة الإنتاجية نفسها في الوقت نفسه، في كم ساعة تُنتج الطلبية؟",
    f"{ar(hours_two)} ساعات",
    [f"{ar(12)} ساعة", f"{ar(hours_one)} ساعات", f"ساعتين"],
    [f"الآلة الواحدة تنتج ١/{ar(hours_one)} من الطلبية في الساعة.",
     f"الآلتان تنتجان ٢/{ar(hours_one)}، أي ١/{ar(hours_two)} في الساعة.",
     f"إذن تُنجز الطلبية في {ar(hours_two)} ساعات، وهي نصف الزمن."],
    ["معدل الآلة الواحدة", "مضاعفة المعدل مع آلتين", f"الزمن {ar(hours_two)} ساعات"],
    ["مضاعفة الزمن بدلًا من نصفه", "طرح ساعة كاملة من الزمن"],
    ans=2))

machines, days = 5, 12
work = machines * days
new_days = work // 3
assert (work, new_days) == (60, 20)
ITEMS.append(item("math", "inverse_proportion", "medium",
    f"تنتج {ar(machines)} آلات طلبية في {ar(days)} يومًا. في كم يوم تنتج {ar(3)} آلات الطلبية نفسها بالمعدل نفسه؟",
    f"{ar(new_days)} يومًا",
    [f"{ar(7.2)} يوم", f"{ar(15)} يومًا", f"{ar(18)} يومًا"],
    [f"حجم العمل {ar(machines)} × {ar(days)} = {ar(work)} يوم آلة.",
     f"بـ٣ آلات: {ar(work)} ÷ ٣ = {ar(new_days)} يومًا.",
     "العلاقة عكسية: عدد أقل من الآلات يعني زمنًا أطول."],
    [f"حجم العمل {ar(work)}", "القسمة على ٣ آلات", f"النتيجة {ar(new_days)} يومًا"],
    ["التناسب الطردي فيصبح ٧٫٢ يوم", "طرح آلتين وطرح يومين"],
    ans=3))

# --- percentages, simple -----------------------------------------------------
old, new = 40, 50
pct = (new - old) * 100 // old
assert pct == 25
ITEMS.append(item("math", "percentage_change", "easy",
    f"زاد عدد أعضاء فريق من {ar(old)} إلى {ar(new)}. ما نسبة الزيادة؟",
    percent(pct),
    [percent(20), percent(10), percent(30)],
    [f"مقدار الزيادة {ar(new)} − {ar(old)} = {ar(new - old)}.",
     f"النسبة من العدد الأول {ar(new - old)} ÷ {ar(old)} = {percent(pct)}.",
     "القسمة على العدد الجديد تعطي ٢٠٪ وهي نسبة خاطئة لأن الأساس هو العدد الأول."],
    [f"مقدار الزيادة {ar(new - old)}", f"القسمة على {ar(old)}", f"النسبة {percent(pct)}"],
    ["القسمة على العدد الجديد (٢٠٪)", "اعتبار الزيادة ١٠ نسبتها ١٠٠٪"],
    ans=0))

old, new = 80, 60
pct = (old - new) * 100 // old
assert pct == 25
ITEMS.append(item("math", "percentage_change", "medium",
    f"انخفض سعر جهاز من {ar(old)} جنيهًا إلى {ar(new)} جنيهًا. ما نسبة الانخفاض؟",
    percent(pct),
    [percent(20), percent(33), percent(30)],
    [f"مقدار الانخفاض {ar(old)} − {ar(new)} = {ar(old - new)} جنيهًا.",
     f"النسبة من السعر الأول {ar(old - new)} ÷ {ar(old)} = {percent(pct)}.",
     "القسمة على السعر الجديد تعطي ٣٣٪ تقريبًا، وهي خاطئة لأن الأساس هو السعر قبل الانخفاض."],
    [f"مقدار الانخفاض {ar(old - new)}", f"القسمة على {ar(old)}", f"النسبة {percent(pct)}"],
    ["القسمة على السعر الجديد (٣٣٪)", "طرح النسبتين من ١٠٠"],
    ans=1))

# --- ratio and division ------------------------------------------------------
coffee_total, first_parts, second_parts = 20, 3, 2
unit = coffee_total // (first_parts + second_parts)
first_kg = unit * first_parts
second_kg = unit * second_parts
assert (unit, first_kg, second_kg) == (4, 12, 8)
ITEMS.append(item("math", "ratio_share", "easy",
    f"خُلط {ar(coffee_total)} كيلوغرامًا من نوعين من البن بنسبة {ar(first_parts)} : {ar(second_parts)}. كم كيلوغرامًا من النوع الأول؟",
    f"{ar(first_kg)} كيلوغرامًا",
    [f"{ar(second_kg)} كيلوغرامات", f"{ar(10)} كيلوغرامات", f"{ar(6)} كيلوغرامات"],
    [f"مجموع الأجزاء {ar(first_parts + second_parts)}، وقيمة الجزء {ar(coffee_total)} ÷ {ar(first_parts + second_parts)} = {ar(unit)} كيلوغرام.",
     f"النوع الأول {ar(unit)} × {ar(first_parts)} = {ar(first_kg)} كيلوغرامًا، والثاني {ar(second_kg)}."],
    [f"قيمة الجزء {ar(unit)}", f"الضرب في {ar(first_parts)}", f"النتيجة {ar(first_kg)}"],
    ["قسمة الكمية على ٢ بالتساوي", "الخلط بين النوعين"],
    ans=3))

dividend, divisor = 250, 12
quotient, remainder = divmod(dividend, divisor)
assert (quotient, remainder) == (20, 10)
ITEMS.append(item("math", "remainder", "medium",
    f"وُزّع {ar(dividend)} جنيهًا على {ar(divisor)} شخصًا بالتساوي، والباقي بقي في الصندوق. كم بقي في الصندوق؟",
    f"{ar(remainder)} جنيهًا",
    [f"{ar(12)} جنيهًا", f"{ar(5)} جنيهات", f"جنيهان"],
    [f"{ar(divisor)} × {ar(quotient)} = {ar(divisor * quotient)} جنيهًا وُزّعت.",
     f"الباقي {ar(dividend)} − {ar(divisor * quotient)} = {ar(remainder)} جنيهًا، وهو أقل من {ar(divisor)} كما يجب."],
    [f"حاصل القسمة {ar(quotient)}", f"الباقي {ar(remainder)} جنيهًا"],
    ["أخذ الجزء العشري من القسمة كباقي", "توزيع الباقي على شخص واحد"],
    ans=0))

# --- average, simple ---------------------------------------------------------
students, avg_score = 4, 15
total_score = students * avg_score
assert total_score == 60
ITEMS.append(item("math", "average", "easy",
    f"متوسط درجات {ar(students)} طلاب في اختبار قصير {ar(avg_score)} درجة. ما مجموع درجاتهم؟",
    ar(total_score),
    [ar(19), ar(45), ar(30)],
    [f"المتوسط = المجموع ÷ عدد الطلاب، إذن المجموع = المتوسط × العدد.",
     f"المجموع {ar(avg_score)} × {ar(students)} = {ar(total_score)} درجة.",
     f"التحقق: {ar(total_score)} ÷ {ar(students)} = {ar(avg_score)}."],
    [f"ضرب المتوسط في عدد الطلاب", f"المجموع {ar(total_score)}"],
    ["جمع المتوسط وعدد الطلاب (١٩)", "قسمة المتوسط على العدد"],
    ans=3))
