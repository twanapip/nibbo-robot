#!/usr/bin/env python3
"""Check the translations in i18n/ and embed them into docs/index.html.

i18n/strings.json  {"1": "English text", ...}       the master list (do not reorder)
i18n/<code>.json   ["translation of 1", "translation of 2", ...]   same order, same length

Each translation must keep the same HTML tags and {placeholders} as the English, and every number
in the English (extra counters like Japanese 2 本 are fine), which also catches lines out of order. Run:  python3 tools/embed_i18n.py
"""
import json, re, sys, pathlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "docs" / "index.html"
norm = lambda s: re.sub(r"\s+", " ", s).strip()
tags = lambda s: sorted(re.findall(r"</?[a-z]+", s))
holes = lambda s: sorted(re.findall(r"\{\w+\}", s))
nums = lambda s: sorted(re.findall(r"\d+(?:\.\d+)?", re.sub(r"<[^>]*>", "", s)))

en = json.loads((ROOT / "i18n" / "strings.json").read_text(encoding="utf-8"))
keys = [en[str(i)] for i in range(1, len(en) + 1)]
out, problems = {}, 0
for f in sorted((ROOT / "i18n").glob("*.json")):
    if f.name == "strings.json":
        continue
    tr = json.loads(f.read_text(encoding="utf-8"))
    if len(tr) != len(keys):
        sys.exit(f"{f.name}: {len(tr)} lines, expected {len(keys)}")
    for i, (a, b) in enumerate(zip(keys, tr), 1):
        for name, fn in (("tags", tags), ("placeholders", holes), ("numbers", nums)):
            if (Counter(fn(a)) - Counter(fn(b))) if name == "numbers" else fn(a) != fn(b):
                problems += 1
                print(f"{f.name} #{i} {name} differ:\n  en: {a}\n  {f.stem}: {b}")
    out[f.stem] = {norm(a): b for a, b in zip(keys, tr) if b and b != a}
    print(f"{f.stem}: {len(out[f.stem])} strings")
if problems:
    sys.exit(f"{problems} problem(s); nothing embedded")
page = PAGE.read_text(encoding="utf-8")
new = re.sub(r"/\*I18N-START\*/.*?/\*I18N-END\*/",
             lambda m: "/*I18N-START*/" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "/*I18N-END*/",
             page, count=1, flags=re.S)
assert new != page or "/*I18N-START*/" in page
PAGE.write_text(new, encoding="utf-8")
print("embedded", ", ".join(out))
