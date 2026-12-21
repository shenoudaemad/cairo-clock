"""Checks for cairo-clock. Run: python3 verify.py  (exit 0 = all pass)."""
import json
import os
import re
import sys
from datetime import datetime, timezone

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

# ---- data matches a fresh read of tzdata ----
fresh = model.build()
check("144 transitions since 1940", len(data["transitions"]) == 144 == len(fresh["transitions"]),
      "%d/%d" % (len(data["transitions"]), len(fresh["transitions"])))
check("data.js equals a fresh tzdata read", data["transitions"] == fresh["transitions"])
check("year rows 1940-2031", [r["y"] for r in data["years"]] == list(range(1940, 2032)))
check("72 forward and 72 back", data["stats"]["forwards"] == 72 and data["stats"]["backwards"] == 72)
check("every change is +1h or -1h", all(abs(t["to"] - t["from"]) == 1 for t in data["transitions"]))
check("only offsets 2 and 3", all(t["from"] in (2, 3) and t["to"] in (2, 3) for t in data["transitions"]))
check("transitions are in order", all(
    data["transitions"][i]["utc"] < data["transitions"][i + 1]["utc"]
    for i in range(len(data["transitions"]) - 1)))

years = {r["y"]: r["days"] for r in data["years"]}
check("no daylight saving 2011-2013", all(years[y] == 0 for y in (2011, 2012, 2013)))
check("daylight saving returned in 2014", years[2014] > 0)
check("no daylight saving 2015-2022", all(years[y] == 0 for y in range(2015, 2023)))
check("daylight saving back from 2023", all(years[y] > 150 for y in range(2023, 2032)))
check("no daylight saving 1946-1956", all(years[y] == 0 for y in range(1946, 1957)))
check("1943 is the longest year at 214 days", years[1943] == 214 and years[1943] == max(years.values()))
check("longest gap is 1946-1956", data["stats"]["longest_gap"] == [1946, 1956], str(data["stats"]["longest_gap"]))
nxt = data["stats"]["next"]
check("next change is 30 Apr 2027, +1h", nxt and nxt["date"] == "2027-04-30" and nxt["to"] == 3, str(nxt))

# ---- page ----
check("page loads data.js and app.js", 'src="data.js"' in html and 'src="app.js"' in html)
ar_blocks = len(re.findall(r'class="[^"]*\bar\b', html))
en_blocks = len(re.findall(r'class="[^"]*\ben\b', html))
check("page is bilingual (>=15 blocks each)", ar_blocks >= 15 and en_blocks >= 15, "%d/%d" % (ar_blocks, en_blocks))
check("page has viewport meta and a title", 'name="viewport"' in html and "<title>" in html)
check("no external script, style or font", not re.search(r'<(script|link)[^>]+(src|href)="https?://', html))
check("app.js makes no network calls", "fetch(" not in app and "XMLHttpRequest" not in app)
ids = set(re.findall(r'getElementById\("([^"]+)"\)', app))
missing_ids = sorted(i for i in ids if 'id="%s"' % i not in html)
check("every id app.js needs exists in the page", not missing_ids, str(missing_ids))
check("page names the source (IANA tz)", "IANA tz" in html)
check("page states the law the future dates follow",
      "آخر جمعة في أبريل" in html and "last Friday of April" in html)

# ---- README ----
check("README has both languages", "# ساعة مصر" in readme and "# Egypt's clock" in readme)
check("README states the limits", "حدود لازم تتعرف" in readme and "## Limits" in readme)
check("README carries the live link", "https://shenoudaemad.github.io/cairo-clock/" in readme)
check("README says how to run it", "python3 -m http.server" in readme)
check("changelog has v1.0.0", "v1.0.0" in read("changelog.md"))
check("license is MIT", "MIT License" in read("LICENSE"))

failed = [c for c in checks if not c[1]]
for name, ok, detail in checks:
    print(("PASS  " if ok else "FAIL  ") + name + (("  [" + detail + "]") if detail and not ok else ""))
print("\n%d checks, %d passed, %d failed" % (len(checks), len(checks) - len(failed), len(failed)))
sys.exit(1 if failed else 0)
