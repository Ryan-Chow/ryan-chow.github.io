import sys, json, pathlib
ROOT = pathlib.Path(sys.argv[1])

def page(title, desc, canonical, body, nav_current=None, extra_head='', og_image='https://peerprepacademy.com/logo.png'):
    def nav(href, label):
        cur = ' aria-current="page"' if label == nav_current else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<link rel="icon" href="/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;600&family=Barlow:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/blog/blog.css">
{extra_head}
</head>
<body>
<a href="/book/" class="dropin-bar"><span class="tag">New</span><span>Drop-in tutoring from $29.99 · as soon as 2 hours from now · no account needed</span><span class="go">Book now →</span></a>
<nav class="nav">
  <a href="/" class="nav-brand">
    <svg width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="var(--color-accent)" stroke-width="1.5" aria-hidden="true"><rect x="4.75" y="4.75" width="24.5" height="24.5"></rect><path d="M11 24V17M17 24V13M23 24V9"></path><path d="M2 4.75h5.5M4.75 2v5.5M26.5 4.75H32M29.25 2v5.5M2 29.25h5.5M4.75 26.5V32M26.5 29.25H32M29.25 26.5V32" stroke="color-mix(in srgb, var(--color-text) 45%, transparent)"></path></svg>
    <span class="t"><span class="t1">Peer Prep</span><span class="t2">Academy</span></span>
  </a>
  <span class="nav-links">
    {nav('/#subjects','Subjects')}
    {nav('/#quote','Pricing')}
    {nav('/#refer','Refer')}
    {nav('/#tutors','Tutors')}
    {nav('/#faq','FAQ')}
    {nav('/blog/','Blog')}
    {nav('/book/','Drop-in')}
  </span>
  <a class="btn btn-primary" href="/#quote">Build your quote</a>
</nav>
<div class="wrap">
{body}
<footer>
  <span>Peer Prep Academy · San Francisco, CA · Serving students across the Bay Area</span>
  <span>Online everywhere in the Bay · In person in San Francisco</span>
  <div style="flex-basis:100%;display:flex;gap:20px;flex-wrap:wrap;margin-top:4px">
    <a href="/blog/">Blog</a>
    <a href="/book/">Book a drop-in</a>
    <span>© 2026 Peer Prep Academy. All rights reserved.</span>
  </div>
</footer>
</div>
</body>
</html>
'''

posts = json.loads((ROOT/'blog/posts.json').read_text())

# ---- each post
for p in posts:
    body_html = (ROOT/'blog'/p['slug']/'body.html').read_text()
    canonical = f"https://peerprepacademy.com/blog/{p['slug']}/"
    ld = {"@context":"https://schema.org","@type":"Article","headline":p['title'],"description":p['desc'],
          "datePublished":p['date'],"dateModified":p['date'],"mainEntityOfPage":canonical,
          "author":{"@type":"Person","name":"Ryan Chow","url":"https://peerprepacademy.com/#tutors"},
          "publisher":{"@type":"Organization","name":"Peer Prep Academy","url":"https://peerprepacademy.com/","logo":{"@type":"ImageObject","url":"https://peerprepacademy.com/logo.png"}}}
    if p.get('faq'):
        ld = [ld, {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]}]
    head = '<script type="application/ld+json">'+json.dumps(ld)+'</script>'
    hero = f'<figure class="hero"><img src="/blog/{p["slug"]}/{p["hero"]}" alt="{p.get("hero_alt","")}" width="1600" height="900"></figure>' if p.get('hero') else ''
    body = f'''<article class="article">
<span class="kicker">{p['kicker']}</span>
<h1>{p['title']}</h1>
{hero}<p class="byline"><span>By <a href="/#tutors">Ryan Chow</a>, 1560 SAT, co-founder of Peer Prep Academy</span><span>·</span><time datetime="{p['date']}">{p['date_human']}</time><span>·</span><span>{p['read']} min read</span></p>
{body_html}
<div class="author"><img src="/ryan-photo.jpg" alt="Ryan Chow"><div><b>Ryan Chow</b> scored a 1560 on the digital SAT (800 Math) and co-founded Peer Prep Academy, where top-1% peer tutors work one-on-one with Bay Area high schoolers.</div></div>
</article>'''
    og = f"https://peerprepacademy.com/blog/{p['slug']}/{p['hero']}" if p.get('hero') else 'https://peerprepacademy.com/logo.png'
    (ROOT/'blog'/p['slug']/'index.html').write_text(page(p['title'], p['desc'], canonical, body, 'Blog', head, og))

# ---- index
cards = '\n'.join(f'''<a class="post-card" href="/blog/{p['slug']}/">{('<img src="/blog/'+p['slug']+'/'+p['hero']+'" alt="" loading="lazy">') if p.get('hero') else ''}<span class="meta">{p['kicker']} · {p['date_human']}</span><h3>{p['title']}</h3><p>{p['desc']}</p></a>''' for p in posts)
body = f'''<section style="padding:40px 0 24px"><span class="kicker">Blog</span><h1 style="font-size:clamp(36px,5vw,52px);margin:0 0 10px">Study guides from top-1% tutors</h1><p style="font-size:17px;line-height:26px;max-width:62ch;margin:0 0 8px;color:color-mix(in srgb,var(--color-text) 75%,transparent)">Week-by-week plans, score-report breakdowns and the habits that actually move SAT and AP scores. Written by the tutors who teach them.</p><hr class="hr" style="margin-top:24px"></section>
<div class="posts">{cards}</div>'''
(ROOT/'blog/index.html').write_text(page('Blog | Peer Prep Academy', 'SAT and AP study guides from Peer Prep Academy tutors who scored in the top 1%.', 'https://peerprepacademy.com/blog/', body, 'Blog'))
print('built', len(posts), 'posts')
