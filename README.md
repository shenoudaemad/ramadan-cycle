# رمضان في القاهرة: الصيام كام ساعة؟

> **سؤال الصفحة:** أول يوم رمضان في القاهرة، الصيام بيطول كام ساعة — وإزاي الرقم ده بيتغير على مدار ٣٣ سنة؟

**اللايف:** https://shenoudaemad.github.io/ramadan-cycle/

الصفحة بتفتح على رقم واحد: طول الصيام في القاهرة أول يوم رمضان ١٤٤٨ (فبراير ٢٠٢٧) — **١٢ ساعة و٢٥ دقيقة** من الفجر للمغرب. وتحتيه الحاجة اللي محدش بيحسبها: الرقم ده مش ثابت. السنة الهجرية أقصر من الشمسية بـ١١ يوم، فرمضان بيلف على فصول السنة كل ٣٣ سنة، والصيام في نفس المدينة بيتنقل بين **١١ ساعة و٤٦ دقيقة** (ديسمبر ٢٠٣٠) و**١٥ ساعة و٥١ دقيقة** (يونيو ٢٠٤٧).

الصفحة فيها:
- الرقم بتاع رمضان الجاي، بتاريخه وسنته الهجرية.
- أقصر وأطول صيام في الدورة والفرق بينهم.
- رسم بياني ٢٠٢٦ → ٢٠٦٠ لكل أول يوم رمضان.
- جدول بالسنين العشرة الجاية: التاريخ، الفجر، المغرب، طول الصيام.

عربي وإنجليزي بزرار واحد. مفيش API ولا مفتاح ولا شبكة: كل حاجة متحسبة في `model.py` ومتولّدة في `data.js`.

## الصور

![ramadan-cycle live page, Arabic](assets/ramadan-cycle-live-ar.png)
*الصفحة الحية: صيام أول يوم رمضان ١٤٤٨.*

![ramadan-cycle coming years, English](assets/ramadan-cycle-coming-years-en.png)
*الأداة شغالة بالإنجليزي: جدول السنين العشرة الجاية بالفجر والمغرب وطول الصيام.*

![ramadan-cycle chart](assets/ramadan-cycle-chart.png)
*رسم بياني من نفس أرقام `data.js`: طول الصيام ٢٠٢٦ → ٢٠٦٠، وأقصر وأطول يوم في الدورة.*

*Screenshots of the live page and the coming-years table, plus a chart drawn from the same `data.js` numbers.*

## إزاي الأرقام بتتحسب

1. **التاريخ:** التقويم الهجري الحسابي (الخوارزمية الحسابية) — أول رمضان لكل سنة هجرية من ١٤٤٧ لـ١٤٨٢.
2. **الشمس:** حساب موضع الشمس (NOAA) لموقع القاهرة ٣٠.٠٤٤٤° شمال، ٣١.٢٣٥٧° شرق.
   - الفجر عند زاوية ١٩.٥° تحت الأفق (اصطلاح هيئة المساحة المصرية).
   - المغرب عند غروب الشمس (‎−0.833°).
3. **المدة:** المغرب ناقص الفجر، بتوقيت القاهرة القياسي (UTC+2).

**التحقق:** الكود طابق بيانات timeanddate للقاهرة يوم ٩ فبراير ٢٠٢٧ بالدقيقة — الشروق ٦:٤٠، الغروب ١٧:٣٨، الفجر (زاوية ١٨°) ٥:١٩. و`verify.py` بيعيد الفحص ده في كل تشغيل.

## حدود لازم تتعرف

- **التاريخ حسابي مش رسمي.** بداية رمضان في مصر بتتعلن بالرؤية، وممكن تفرق يوم قبل أو بعد. الأرقام في الصفحة على الحساب.
- **زاوية الفجر ١٩.٥°.** لو استخدمت ١٨° الفجر يتأخر شوية والصيام يقصر ٦–٩ دقايق.
- **المغرب** عند غروب الشمس عند سطح البحر؛ الارتفاع والانكسار ممكن يغيروا دقيقة أو دقيقتين.
- **التوقيت القياسي بس (UTC+2).** لو فيه توقيت صيفي وقت رمضان، الساعة المحلية +٣ لكن طول الصيام ما بيتغيرش.
- **القاهرة بس.** الإسكندرية وأسوان يختلفوا دقايق بخط العرض.
- الأرقام لأول يوم رمضان، مش لكل أيام الشهر (الصيام بيطول شوية في نص الشهر).

## تشغيل محلي

```bash
git clone https://github.com/shenoudaemad/ramadan-cycle.git
cd ramadan-cycle
python3 -m http.server 8000   # افتح http://localhost:8000
```

أو افتح `index.html` على طول — مفيش build ولا تبعيات.

## التحقق

```bash
python3 verify.py
```

## الملفات

| ملف | إيه فيه |
| --- | --- |
| `index.html` | الصفحة، عربي/إنجليزي |
| `data.js` | ٣٦ سنة: التاريخ والفجر والمغرب وطول الصيام |
| `app.js` | العرض والرسم واللغة |
| `model.py` | التقويم وحساب الشمس (بيولّد `data.js`) |
| `verify.py` | الفحوصات |
| `changelog.md` | سجل التغييرات |

---

# Ramadan in Cairo: how long is the fast? (English)

> **The question:** on the first day of Ramadan in Cairo, how many hours is the fast — and how does that number change over a 33-year cycle?

**Live:** https://shenoudaemad.github.io/ramadan-cycle/

The page opens on one number: the fast in Cairo on the first day of Ramadan 1448 (February 2027) — **12 hours 25 minutes** from dawn to sunset. Under it sits what nobody counts: that number is not fixed. The Hijri year is 11 days shorter than the solar year, so Ramadan drifts through the seasons on a 33-year cycle, and in the same city the fast moves between **11h 46m** (December 2030) and **15h 51m** (June 2047).

The page shows the next Ramadan with its date, the shortest and longest fast in the cycle and the gap between them, a 2026 → 2060 chart, and a table of the next ten years with dawn, sunset and length.

Arabic and English, one button. No API, no key, no network: everything is computed in `model.py` and written to `data.js`.

## How the numbers are made

1. **Date:** the arithmetic (tabular) Hijri calendar, 1 Ramadan for Hijri years 1447–1482.
2. **Sun:** NOAA solar position for Cairo, 30.0444°N 31.2357°E. Dawn at 19.5° below the horizon (the Egyptian General Authority of Survey convention), sunset at −0.833°.
3. **Length:** sunset minus dawn, in Cairo standard time (UTC+2).

**Validation:** the code reproduced timeanddate's Cairo figures for 9 February 2027 to the minute — sunrise 6:40, sunset 17:38, dawn (18° angle) 5:19. `verify.py` re-runs that check every time.

## Limits

- **The date is arithmetic, not official.** Egypt announces the start by sighting; it can fall a day either way.
- **Dawn angle 19.5°.** With 18° dawn is later and the fast 6–9 minutes shorter.
- **Sunset** is the sea-level event; altitude and refraction can shift it a minute or two.
- **Standard time only (UTC+2).** During daylight saving the wall clock is +3, but the length of the fast does not change.
- **Cairo only.** Alexandria and Aswan differ by minutes with latitude.
- Figures are for the first day of Ramadan, not every day of the month (the fast lengthens slightly mid-month).

## Run it locally

```bash
git clone https://github.com/shenoudaemad/ramadan-cycle.git
cd ramadan-cycle
python3 -m http.server 8000
```

Or just open `index.html` — no build, no dependencies.

## License

MIT — see `LICENSE`.
