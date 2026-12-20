"""Checks for ramadan-cycle. Run: python3 verify.py  (exit 0 = all pass)."""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model  # noqa: E402

checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return f.read()


required = ["index.html", "app.js", "data.js", "model.py", "verify.py",
            "README.md", "LICENSE", "changelog.md"]
missing = [f for f in required if not os.path.exists(os.path.join(HERE, f))]
check("all 8 files present", not missing, str(missing))

html = read("index.html")
app = read("app.js")
readme = read("README.md")
raw = read("data.js")
data = json.loads(raw[raw.index("{"): raw.rindex("}") + 1])
rows = data["rows"]

# ---- solar model vs published Cairo times (timeanddate, 2027-02-09, UTC+2) ----
sunrise = model.solar_event(2027, 2, 9, -0.833, True)
sunset = model.solar_event(2027, 2, 9, -0.833, False)
dawn18 = model.solar_event(2027, 2, 9, -18.0, True)
check("sunrise 2027-02-09 is 06:40 (+-1 min)", abs(sunrise * 60 - (6 * 60 + 40)) <= 1, "%.2f" % sunrise)
check("sunset 2027-02-09 is 17:38 (+-1 min)", abs(sunset * 60 - (17 * 60 + 38)) <= 1, "%.2f" % sunset)
check("dawn at 18 deg is 05:19 (+-1 min)", abs(dawn18 * 60 - (5 * 60 + 19)) <= 1, "%.2f" % dawn18)

# ---- calendar ----
check("36 Hijri years 1447-1482", len(rows) == 36 and rows[0]["ah"] == 1447 and rows[-1]["ah"] == 1482,
      "%d rows" % len(rows))
check("dates strictly increase", all(
    (rows[i]["y"], rows[i]["m"], rows[i]["d"]) < (rows[i + 1]["y"], rows[i + 1]["m"], rows[i + 1]["d"])
    for i in range(len(rows) - 1)))
check("1 Ramadan 1447 is 18 Feb 2026 (tabular)",
      (rows[0]["y"], rows[0]["m"], rows[0]["d"]) == (2026, 2, 18),
      str((rows[0]["y"], rows[0]["m"], rows[0]["d"])))
check("1 Ramadan 1448 is 8 Feb 2027 (tabular)",
      (rows[1]["y"], rows[1]["m"], rows[1]["d"]) == (2027, 2, 8),
      str((rows[1]["y"], rows[1]["m"], rows[1]["d"])))
check("hijri years match the Gregorian years they land in",
      all(abs((r["y"] - 2026) - (r["ah"] - 1447)) <= 1 for r in rows))

# ---- fasting lengths ----
check("every fast is 11-16.5 hours", all(11 <= r["hours"] <= 16.5 for r in rows))
check("sunset always after dawn", all(r["maghrib"] > r["fajr"] for r in rows))
check("length equals sunset minus dawn", all(abs((r["maghrib"] - r["fajr"]) - r["hours"]) < 0.02 for r in rows))
mn = min(rows, key=lambda r: r["hours"])
mx = max(rows, key=lambda r: r["hours"])
check("shortest fast is Dec 2030 at 11.7-11.9h", mn["y"] == 2030 and mn["m"] == 12 and 11.7 <= mn["hours"] <= 11.9,
      "%s %.2f" % (mn["y"], mn["hours"]))
check("longest fast is 2047 at 15.7-16.0h", mx["y"] == 2047 and 15.7 <= mx["hours"] <= 16.0,
      "%s %.2f" % (mx["y"], mx["hours"]))
check("2027 fast is 12h20-12h35", 12.33 <= rows[1]["hours"] <= 12.58, "%.2f" % rows[1]["hours"])
check("drift covers at least 3.5 hours", (mx["hours"] - mn["hours"]) >= 3.5, "%.2f" % (mx["hours"] - mn["hours"]))

# ---- page ----
check("page loads data.js and app.js", 'src="data.js"' in html and 'src="app.js"' in html)
ar_blocks = len(re.findall(r'class="[^"]*\bar\b', html))
en_blocks = len(re.findall(r'class="[^"]*\ben\b', html))
check("page is bilingual (>=15 blocks each)", ar_blocks >= 15 and en_blocks >= 15, "%d/%d" % (ar_blocks, en_blocks))
check("page has viewport meta and a title", 'name="viewport"' in html and "<title>" in html)
check("no external script, style or font",
      not re.search(r'<(script|link)[^>]+(src|href)="https?://', html))
check("app.js makes no network calls", "fetch(" not in app and "XMLHttpRequest" not in app)
ids = set(re.findall(r'getElementById\("([^"]+)"\)', app))
missing_ids = sorted(i for i in ids if 'id="%s"' % i not in html)
check("every id app.js needs exists in the page", not missing_ids, str(missing_ids))
check("page says the date is arithmetic, not official",
      "التاريخ حسابي" in html and "the date is arithmetic" in html)
check("page states the dawn angle", "١٩.٥" in html and "19.5" in html)

# ---- README ----
check("README has both languages", "# رمضان في القاهرة" in readme and "# Ramadan in Cairo" in readme)
check("README states the limits", "حدود لازم تتعرف" in readme and "## Limits" in readme)
check("README carries the live link", "https://shenoudaemad.github.io/ramadan-cycle/" in readme)
check("README says how to run it", "python3 -m http.server" in readme)
check("README records the validation", "timeanddate" in readme)
check("changelog has v1.0.0", "v1.0.0" in read("changelog.md"))
check("license is MIT", "MIT License" in read("LICENSE"))

failed = [c for c in checks if not c[1]]
for name, ok, detail in checks:
    print(("PASS  " if ok else "FAIL  ") + name + (("  [" + detail + "]") if detail and not ok else ""))
print("\n%d checks, %d passed, %d failed" % (len(checks), len(checks) - len(failed), len(failed)))
sys.exit(1 if failed else 0)
