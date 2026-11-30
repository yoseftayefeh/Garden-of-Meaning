#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ساخت صفحات ایستای هر دفاع (defense/<id>.html) از روی JSON جاسازی‌شده در defense.html.

چرا: دستور کار فاز ۵ — «هر دفاع نشانی مستقل داشته باشد» و پیش‌رندرِ بدون جاوااسکریپت.
اجرا: python3 tools/build_defense_pages.py
"""
import json
import pathlib
import re
import html

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "defense.html").read_text(encoding="utf-8")
m = re.search(r'<script id="defense-data" type="application/json">(.*?)</script>', src, re.S)
if not m:
    raise SystemExit("defense-data JSON not found in defense.html")
data = json.loads(m.group(1))
cards = data["cards"]
tierFa = data["tierFa"]
cat_fa = {"related": "مفهوم مرتبط — دفاع کلاسیک نیست", "coping": "مهارت مقابله‌ای — دفاع نیست"}


def esc(t):
    return html.escape(t or "", quote=True)


def level_chip(c):
    out = [f'<span class="chip lv-{esc(c["level"])}">{esc(tierFa.get(c["level"], c["level"]))}</span>']
    cat = c.get("category")
    if cat in cat_fa:
        out.append(f'<span class="chip cat">{esc(cat_fa[cat])}</span>')
    return " ".join(out)


TEMPLATE = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{fa} ({en}) | باغ معنا</title>
<meta name="description" content="{fa}: {definition}">
<link rel="canonical" href="https://yoseftayefeh.github.io/Garden-of-Meaning/defense/{id}.html">
<meta property="og:type" content="article">
<meta property="og:title" content="{fa} ({en}) | باغ معنا">
<meta property="og:description" content="{definition}">
<meta property="og:url" content="https://yoseftayefeh.github.io/Garden-of-Meaning/defense/{id}.html">
<link rel="icon" type="image/png" sizes="192x192" href="../icon-192.png">
<style>
@font-face{{font-family:"Vazirmatn";src:url("../fonts/vazirmatn.ttf") format("truetype");font-weight:100 900;font-display:swap}}
@font-face{{font-family:"Noto Naskh Arabic";src:url("../fonts/notonaskh.ttf") format("truetype");font-weight:400 700;font-display:swap}}
:root{{--bg:#F2EADA;--surface:#FBF7EC;--ink:#1F2937;--ink-soft:#40342a;--muted:#54625a;--line:#d8cbaa;--green:#1F4A32;--gold:#7a5c1e}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:"Vazirmatn",Tahoma,sans-serif;line-height:1.9}}
main{{max-width:46rem;margin:0 auto;padding:2.5rem 1.25rem 4rem}}
.crumbs{{font-size:.85rem;color:var(--muted)}} .crumbs a{{color:var(--green);text-decoration:none;font-weight:700}} .crumbs a:hover{{text-decoration:underline}}
h1{{font-size:2rem;margin:.75rem 0 0;color:#1F2937}} .en{{color:var(--muted);font-size:.95rem;direction:ltr;text-align:right}}
.chip{{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:.15rem .8rem;font-size:.78rem;font-weight:700;color:var(--ink-soft);background:var(--surface);margin-inline-end:.35rem}}
.chip.cat{{border-style:dashed;color:#78464A}}
.chip.lv-mature{{color:#1F4A32}} .chip.lv-neurotic{{color:#8A6522}} .chip.lv-immature{{color:#A63F1F}} .chip.lv-narcissistic{{color:#3A5B86}}
h2{{font-size:1.05rem;color:var(--green);margin:1.6rem 0 .4rem}}
.card{{background:var(--surface);border:1px solid var(--line);border-radius:1.25rem;padding:1.4rem 1.6rem;margin-top:1rem}}
ul{{padding-inline-start:1.2rem}} li{{margin:.35rem 0}}
.verse{{font-family:"Noto Naskh Arabic",serif;background:#223328;color:#EDE6D3;border-radius:.9rem;padding:1rem 1.3rem;font-size:1.05rem;line-height:2.2}}
.verse small{{display:block;color:#B9A0A0;font-size:.78rem;margin-top:.5rem;font-family:"Vazirmatn"}}
.meta{{color:var(--muted);font-size:.85rem}}
.back{{display:inline-flex;gap:.5rem;margin-top:2rem;color:var(--green);font-weight:700;text-decoration:none}} .back:hover{{text-decoration:underline}}
</style>
</head>
<body>
<main>
<nav class="crumbs"><a href="../index.html">باغ معنا</a> ← <a href="../defense.html">فهرست دفاع‌ها</a></nav>
<h1>{fa}</h1>
<p class="en">{en}</p>
<p style="margin-top:.6rem">{chips}</p>
<section class="card">
<h2>تعریف</h2>
<p>{definition}</p>
<h2>نمونه‌ها</h2>
<ul>{examples}</ul>
<h2>نشانهٔ شناخت</h2>
<p>{signal}</p>
{verse}
<h2>منبع</h2>
<p class="meta">{source}</p>
<h2>معادل DMRS</h2>
<p class="meta" dir="ltr" style="text-align:right">{dmrs}</p>
</section>
<a class="back" href="../defense.html">← بازگشت به فهرست دفاع‌ها</a>
</main>
</body>
</html>
"""

outdir = ROOT / "defense"
outdir.mkdir(exist_ok=True)
for c in cards:
    v = c.get("verse")
    if v:
        verse = (
            f'<h2>پیوند ادبی</h2><p class="verse">{esc(v["text"])}'
            f'<small>{esc(v.get("poet", ""))}'
            + (f' — {esc(v.get("ref", ""))}' if v.get("ref") else "")
            + (f' — {esc(v.get("url", ""))}' if v.get("url") else "")
            + "</small></p>"
        )
    else:
        verse = ""
    page = TEMPLATE.format(
        id=esc(c["id"]), fa=esc(c["fa"]), en=esc(c.get("en", "")),
        definition=esc(c["definition"]),
        examples="".join(f"<li>{esc(e)}</li>" for e in c.get("examples", [])),
        signal=esc(c.get("signal", "")),
        verse=verse,
        source=esc(c.get("source", "—")),
        dmrs=esc(c.get("dmrs", "—")),
        chips=level_chip(c),
    )
    (outdir / (c["id"] + ".html")).write_text(page, encoding="utf-8")
print("written:", len(list(outdir.glob("*.html"))))
