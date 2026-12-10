#!/usr/bin/env python3
"""Builds /community/ (hub) and one page per book community."""
import os, html, time
ROOT = os.path.join(os.path.dirname(__file__), "..")
V = str(int(time.time()))
PAGES = [("", "Reader Communities · Manuel R. Aragon", "Free reader communities for Manuel R. Aragon's books. Ask questions, get weekly tips, learn from other readers.", "/og.jpg"),
         ("the-tax-perspective", "The Tax Perspective Community · Manuel R. Aragon", "A free community for readers of The Tax Perspective. Ask Manuel tax questions and get weekly tips.", "/og-books.jpg"),
         ("your-past-is-a-lesson", "Your Past Is a Lesson Community · Manuel R. Aragon", "A free community for readers of Your Past Is a Lesson, Not a Life Sentence. Share progress and ask Manuel.", "/your-past-is-a-lesson/og.jpg")]
ARW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
LOGO={
 "your-past-is-a-lesson":('<svg class="lm" viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="12" fill="#0B2350"/><path d="M10 33h7v-6h6v-6h6v-6h5" fill="none" stroke="#F2B33D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="34" cy="15" r="2.6" fill="#F2B33D"/></svg>',"Your Past Is a Lesson","Reader community"),
 "the-tax-perspective":('<svg class="lm" viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="12" fill="#0F3D2A"/><circle cx="15.5" cy="15.5" r="4.2" fill="none" stroke="#D9B866" stroke-width="2.8"/><circle cx="28.5" cy="28.5" r="4.2" fill="none" stroke="#D9B866" stroke-width="2.8"/><path d="M30 13 14 31" stroke="#D9B866" stroke-width="2.8" stroke-linecap="round"/></svg>',"The Tax Perspective","Reader community"),
 "":('<svg class="lm" viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="12" fill="#0B2350"/><circle cx="17" cy="18" r="4.6" fill="none" stroke="#F2B33D" stroke-width="2.6"/><circle cx="28" cy="18" r="4.6" fill="none" stroke="#fff" stroke-width="2.6" opacity=".9"/><path d="M9.5 32c1.2-4.6 4.4-7 7.5-7s6.3 2.4 7.5 7M20.5 32c1.2-4.6 4.4-7 7.5-7s6.3 2.4 7.5 7" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" opacity=".9"/></svg>',"Reader Communities","Manuel R. Aragon’s books")}
HR={"your-past-is-a-lesson":'<a class="hl" href="/community/">All communities</a><a class="hb" href="#access">Get access</a>',
    "the-tax-perspective":'<a class="hl" href="/community/">All communities</a><a class="hb" href="#access">Get access</a>',
    "":'<a class="hl" href="/">Main site</a>'}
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
<header class="ch"><div class="wrap"><div class="hp"><a class="clogo" href="{'/community/'+slug+'/' if slug else '/community/'}" aria-label="{e(LOGO[slug][1])} home">{LOGO[slug][0]}<span><b>{e(LOGO[slug][1])}</b><small>{e(LOGO[slug][2])}</small></span></a><div class="me">{HR[slug]}<div id="me"></div></div></div></div></header>
<main><div class="wrap {'cm' if slug else 'hub'}" id="app"></div></main>
<footer class="cf"><div class="wrap"><span>{e(LOGO[slug][1])+" · Reader community" if slug else "Reader Communities"}</span><span>Hosted by <a href="/">Manuel R. Aragon</a></span></div></footer>
<script src="/community/config.js?v={V}"></script>
<script>(function(){{var go=function(){{var a=document.createElement('script');a.src='/community/app.js?v={V}';document.body.appendChild(a)}};var c=window.CM_CONFIG||{{}};if(c.url&&c.key){{var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.min.js';s.onload=go;s.onerror=go;document.body.appendChild(s)}}else go()}})()</script>
</body></html>
'''
    d = os.path.join(ROOT, "community", slug) if slug else os.path.join(ROOT, "community")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page)
print("ok")
