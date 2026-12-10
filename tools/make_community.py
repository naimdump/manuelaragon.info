#!/usr/bin/env python3
"""Builds /community/ (hub) and one page per book community."""
import os, html, time
ROOT = os.path.join(os.path.dirname(__file__), "..")
V = str(int(time.time()))
PAGES = [("", "Reader Communities · Manuel R. Aragon", "Free reader communities for Manuel R. Aragon's books. Ask questions, get weekly tips, learn from other readers.", "/og.jpg"),
         ("the-tax-perspective", "The Tax Perspective Community · Manuel R. Aragon", "A free community for readers of The Tax Perspective. Ask Manuel tax questions and get weekly tips.", "/og-books.jpg"),
         ("your-past-is-a-lesson", "Your Past Is a Lesson Community · Manuel R. Aragon", "A free community for readers of Your Past Is a Lesson, Not a Life Sentence. Share progress and ask Manuel.", "/your-past-is-a-lesson/og.jpg"),
         ("success-dna", "Success DNA Community · Manuel R. Aragon", "A free community for readers of Success DNA. Talk through the ideas and ask Manuel questions.", "/og-books.jpg"),
         ("top-50-fearless-leaders", "Top 50 Fearless Leaders Community · Manuel R. Aragon", "A free community for readers of Top 50 Fearless Leaders, Vol. 5. Talk about resilience and ask Manuel questions.", "/og-books.jpg")]
for slug, title, desc, og in PAGES:
    e = html.escape
    url = "https://manuelraragon.com/community/" + (slug + "/" if slug else "")
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="color-scheme" content="only light"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Manuel R. Aragon"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="https://manuelraragon.com{og}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="https://manuelraragon.com{og}">
<meta name="theme-color" content="#F2F5FA"><link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/playfair-display-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/fonts.css"><link rel="stylesheet" href="/site.css"><link rel="stylesheet" href="/community/app.css?v={V}">
</head>
<body{f' data-community="{slug}"' if slug else ''}>
<header><div class="wrap"><div class="hp"><a class="logo" href="/"><i>MA</i><span>Manuel R. Aragon</span></a><div class="me"><a class="back" href="{'/community/' if slug else '/'}" aria-label="{'All communities' if slug else 'Main site'}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></svg><span>{'All communities' if slug else 'Main site'}</span></a><div id="me"></div></div></div></div></header>
<main><div class="wrap {'cm' if slug else 'hub'}" id="app"></div></main>
<footer><div class="wrap"><span>© 2026 Manuel R. Aragon</span><span>Reader communities</span></div></footer>
<script src="/community/config.js?v={V}"></script>
<script>(function(){{var go=function(){{var a=document.createElement('script');a.src='/community/app.js?v={V}';document.body.appendChild(a)}};var c=window.CM_CONFIG||{{}};if(c.url&&c.key){{var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.min.js';s.onload=go;s.onerror=go;document.body.appendChild(s)}}else go()}})()</script>
</body></html>
'''
    d = os.path.join(ROOT, "community", slug) if slug else os.path.join(ROOT, "community")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page)
print("ok")
