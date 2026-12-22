# ساعة مصر: كل مرة اتغيرت الساعة من ١٩٤٠

> **سؤال الصفحة:** مصر غيّرت ساعتها كام مرة، وامتى بطلت التوقيت الصيفي ورجعت له — والتغيير الجاي امتى؟

**اللايف:** https://shenoudaemad.github.io/cairo-clock/

الصفحة بتفتح على رقم واحد: **١٤٤ تغيير** في الساعة من ١٩٤٠ لحد النهاردة — ٧٢ تقديم و٧٢ تأخير. وتحتيه الحكاية اللي مش بتتقال في خبر واحد: التوقيت الصيفي في مصر شبه ثابت من ١٩٥٧ لـ٢٠١٠، وبعدها بقى قرار بيتاخد ويتلغي — وقف في ٢٠١١–٢٠١٣، ورجع سنة واحدة في ٢٠١٤، واتلغى تاني ٢٠١٥–٢٠٢٢، ورجع في ٢٠٢٣ بصيفي أطول من الأول.

الصفحة فيها:
- التغيير الجاي بتاريخه وساعته واتجاهه (حالياً ٣٠ أبريل ٢٠٢٧، الساعة ١:٠٠ ص، +ساعة).
- أطول فترة من غير توقيت صيفي (١٩٤٦–١٩٥٦) وأطول صيفي في سنة واحدة (٢١٤ يوم في ١٩٤٣).
- رسم بياني: أيام التوقيت الصيفي في كل سنة من ١٩٤٠ لـ٢٠٣١.
- جدول بأول ٦ تغييرات جاية.

عربي وإنجليزي بزرار واحد. مفيش API ولا مفتاح ولا شبكة.

## الصور

![cairo-clock live page, Arabic](assets/cairo-clock-live-ar.png)
*الصفحة الحية: ١٤٤ تغيير والتغيير الجاي.*

![cairo-clock next changes, English](assets/cairo-clock-next-changes-en.png)
*الأداة شغالة بالإنجليزي: جدول التغييرات الستة الجاية.*

![cairo-clock chart](assets/cairo-clock-chart.png)
*رسم بياني من نفس أرقام `data.js`: أيام التوقيت الصيفي في كل سنة من ١٩٤٠ لـ٢٠٣١.*

*Screenshots of the live page and the next-changes table, plus a chart drawn from the same `data.js` numbers.*

## من فين الأرقام

قاعدة بيانات المناطق الزمنية (IANA tz) — سجل `Africa/Cairo`. `model.py` بيقرأ السجل من النظام، يلاقي كل تغيير في فرق التوقيت عن UTC، ويحسب أيام التوقيت الصيفي في كل سنة، وبعدها بيكتب `data.js`. الصفحة بتعرض بس؛ مفيش حساب في المتصفح.

السجل بيغطي ١٩٤٠ → ٢٠٣١: ١٤٤ تغيير، التوقيت الصيفي حاضر في ٧٠ سنة من ٩٢.

## حدود لازم تتعرف

- **المصدر مش سجل حكومي حرفي.** قاعدة IANA هي المرجع اللي كل نظام تشغيل بيستخدمه، بس تفاصيل تواريخ الأربعينات ممكن تختلف عن أرشيف الصحف.
- **التغييرات المستقبلية مبنية على القانون الحالي:** من آخر جمعة في أبريل لآخر خميس في أكتوبر. أي تعديل قانوني بيغيّر التواريخ دي.
- **السجل بيبدأ ١٩٤٠.** مصر غيّرت الساعة قبل كده، والفترة دي مش محسوبة.
- **الأرقام لساعة القاهرة بس** (UTC+2 قياسي / UTC+3 صيفي).
- سنين الحرب في الأربعينات كانت أطول بكتير (٢١٤ يوم) لأن التوقيت كان شغال تقريباً طول السنة.

## تشغيل محلي

```bash
git clone https://github.com/shenoudaemad/cairo-clock.git
cd cairo-clock
python3 -m http.server 8000   # افتح http://localhost:8000
```

أو افتح `index.html` على طول — مفيش build ولا تبعيات.

## التحقق

```bash
python3 verify.py
```

`verify.py` بيعيد قراءة tzdata ويقارنها بـ`data.js`، وبيتأكد من الوقائع المعروفة: مفيش توقيت صيفي في ٢٠١١–٢٠١٣، ولا في ٢٠١٥–٢٠٢٢، وفيه في ٢٠٢٣، والتغيير الجاي ٣٠ أبريل ٢٠٢٧.

## الملفات

| ملف | إيه فيه |
| --- | --- |
| `index.html` | الصفحة، عربي/إنجليزي |
| `data.js` | ١٤٤ تغيير + أيام الصيفي لكل سنة |
| `app.js` | العرض والرسم واللغة |
| `model.py` | قراءة tzdata وتوليد `data.js` |
| `verify.py` | الفحوصات |
| `changelog.md` | سجل التغييرات |

---

# Egypt's clock: every change since 1940 (English)

> **The question:** how many times has Egypt moved its clock, when did it stop daylight saving and start again — and when is the next change?

**Live:** https://shenoudaemad.github.io/cairo-clock/

The page opens on one number: **144 changes** to the clock since 1940 — 72 forward and 72 back. Under it sits the story no single news piece tells: daylight saving was near-permanent from 1957 to 2010, then became a decision taken and undone — paused in 2011–2013, back for one year in 2014, abolished again 2015–2022, and back in 2023 with a longer summer than before.

The page shows the next change with its date, local time and direction (currently 30 April 2027, 01:00, +1 hour), the longest stretch without daylight saving (1946–1956) and the longest single year (214 days in 1943), a bar chart of daylight-saving days per year from 1940 to 2031, and a table of the next six changes.

Arabic and English, one button. No API, no key, no network.

## Where the numbers come from

The IANA time zone database, `Africa/Cairo` record. `model.py` reads the record from the system, finds every change in the UTC offset, counts daylight-saving days per year, and writes `data.js`. The page only renders; nothing is computed in the browser.

The record covers 1940 → 2031: 144 changes, daylight saving present in 70 of 92 years.

## Limits

- **Not a verbatim government log.** IANA is the reference every operating system uses, but 1940s details can differ from newspaper archives.
- **Future changes follow the current law:** last Friday of April to last Thursday of October. A legal change moves them.
- **The record starts in 1940.** Egypt changed its clock earlier; that period is not counted.
- **Cairo only** (UTC+2 standard, UTC+3 summer).
- The wartime years of the 1940s ran far longer (214 days) because the clock stayed shifted almost all year.

## Run it locally

```bash
git clone https://github.com/shenoudaemad/cairo-clock.git
cd cairo-clock
python3 -m http.server 8000
```

Or just open `index.html` — no build, no dependencies.

## License

MIT — see `LICENSE`.
