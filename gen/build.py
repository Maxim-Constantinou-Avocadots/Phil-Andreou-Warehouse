import sys, os, html
sys.path.insert(0, os.path.dirname(__file__))
from data import CATS, SERVICES, PROJECTS, POSTS, JOBS
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '')
E = html.escape
AR = '<svg viewBox="0 0 16 16"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
PH = '<svg viewBox="0 0 16 16" style="width:15px;height:15px;fill:currentColor"><path d="M3.6 1.5 6 4.2 4.7 6.1c.8 1.9 2.3 3.4 4.2 4.2l1.9-1.3 2.7 2.4-1.3 2.4C6.6 13.6 2.4 9.4 1.2 3.8z"/></svg>'
img = lambda k: f'img/{k}.jpg'
ALT=['aisle','mezz','shelf','canti','reach','detail']
def pimg(ci,i):
    return CATS[ci]['img'] if i==0 else ALT[(ci+i*2)%6]
def L(*lines):
    return ''.join(f'<span class="l"><span>{x}</span></span>' for x in lines)
def btn(href, t, cls='b-red'):
    return f'<a class="btn {cls}" href="{href}">{t}<span class="o">{AR}</span></a>'
def telbtn(cls='b-ln'):
    return f'<a class="btn {cls} np" href="tel:+35725865000">{PH}&nbsp;+357 25 865 000</a>'

NAV = [('products.html','Products'),('services.html','Services'),('projects.html','Projects'),('about.html','About'),('news.html','News'),('stores.html','Stores'),('contact.html','Contact')]

def header(cur):
    mega = ''.join(f'<a href="category-{c["slug"]}.html"><div class="im"><img src="{img(c["img"])}" alt="" loading="lazy"></div><b>{c["name"]}</b><span>{len(c["products"])} products</span></a>' for c in CATS)
    links = []
    for h, t in NAV:
        c = ' class="cur"' if h == cur else ''
        if h == 'products.html':
            links.append(f'<div class="dd"><a href="{h}"{c} aria-haspopup="true">{t}</a><div class="mega"><div class="wrap">{mega}</div></div></div>')
        else:
            links.append(f'<a href="{h}"{c}>{t}</a>')
    mm = ''.join(f'<a href="{h}">{t}</a>' for h, t in [('index.html','Home')] + NAV + [('careers.html','Careers')])
    return f'''<header class="nav" id="nav"><div class="wrap">
<a class="logo" href="index.html" aria-label="Phil Andreou home"><svg viewBox="0 0 22 24"><path d="M0 0 22 12 0 24z" fill="#e30613"/></svg><span><b>Phil. Andreou</b><small>Warehouse &amp; shelving</small></span></a>
<nav class="links" aria-label="Main">{''.join(links)}</nav>
<div class="nr"><a class="tel ul" href="tel:+35725865000">+357 25 865 000</a>{btn('#form','Book a free site survey')}<button class="burger" id="burger" aria-label="Open menu" aria-expanded="false"><span></span></button></div>
</div></header>
<div class="mm" id="mm"><nav aria-label="Mobile">{mm}</nav><div class="mc"><a href="tel:+35725865000">+357 25 865 000</a><a href="mailto:info@phil-andreou.com">info@phil-andreou.com</a><span>4 Alpeon Street, Ypsonas, Limassol</span></div></div>'''

PROOF = open(os.path.join(os.path.dirname(__file__), 'proof.html')).read()
FOOT = open(os.path.join(os.path.dirname(__file__), 'footer.html')).read()
def footer(cta=True, **kw):
    return FOOT + '<div class="mbar" id="mbar"><a class="c" href="tel:+35725865000">Call</a><a class="q" href="#form">Book a free site survey</a></div>'

def page(fn, title, desc, cur, body, cta=True, **kw):
    foot = footer(cta, **kw)
    if fn == 'contact.html':
        # the contact page has its own enquiry form, so drop the footer survey block
        a = foot.index('<div class="ctg">')
        b = foot.index('<nav class="fnav"')
        foot = foot[:a] + foot[b:]
        foot = foot.replace('<footer class="ct dk" id="contact">', '<footer class="ct dk ct-min" id="contact">')
        body = body.replace('href="#form"', 'href="#enquiry"')
        foot = foot.replace('href="#form"', 'href="#enquiry"')
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | Phil Andreou</title>
<meta name="claude:search" content="{E(desc)}">
<meta name="description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,300..800;1,62..125,700..900&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<link rel="stylesheet" href="css/cro.css">
<link rel="stylesheet" href="css/footer.css">
</head>
<body>
<script>document.documentElement.classList.add('js')</script>
{header(cur).replace('href="#form"', 'href="#enquiry"') if fn == 'contact.html' else header(cur)}
<main>
{body}
</main>
{foot}
<script src="js/gsap.min.js"></script><script src="js/ScrollTrigger.min.js"></script><script src="js/lenis.min.js"></script><script src="js/site.js"></script><script src="js/cro.js"></script>
</body>
</html>'''
    open(OUT + fn, 'w').write(doc)

HEROS = {
 'Products': ('aisle', [('6','Storage families'),('18','Products'),('Free','Site survey'),('Fixed','Price quotes')]),
 'Services': ('mezz', [('6','Services'),('Own','Install crews'),('Fixed','Price quotes'),('Yearly','Inspections')]),
 'Projects': ('canti', [(str(len(PROJECTS)),'Sample projects'),('5','Districts'),('6','System types'),('All','Of Cyprus')]),
 'News': ('shelf', [(str(len(POSTS)),'Articles'),('Guides','And safety'),('By','Our engineers')]),
 'About': ('aisle', [('Ypsonas','Limassol base'),('All','Of Cyprus'),('Own','Install crews'),('One','Team, start to finish')]),
 'Our stores': ('reach', [('Ypsonas','Head office'),('08 to 17','Monday to Friday'),('Showroom','See systems in person')]),
 'Contact': ('mezz', [('1 day','Reply time'),('Free','Site survey'),('08 to 17','Monday to Friday')]),
 'Careers': ('reach', [(str(len(JOBS)),'Open roles'),('Paid','Training'),('Ypsonas','Base')]),
}
for _c in CATS:
    HEROS[_c['name']] = (_c['img'], [(str(len(_c['products'])),'Products'),(_c['products'][0]['spec'][0][1],_c['products'][0]['spec'][0][0]),('Free','Site survey'),('Own','Install crews')])

def phero(crumbs, tl, lede='', acts='', dark=True, im=None, facts=None):
    cr = '<a href="index.html">Home</a>' + ''.join(f'<span><a href="{h}">{t}</a></span>' if h else f'<span>{t}</span>' for h, t in crumbs)
    key = crumbs[-1][1]
    if acts and key == 'Contact':
        acts = btn('#enquiry', 'Send an enquiry') + telbtn()
    elif acts and key not in ('Careers',):
        acts = btn('#form', 'Book a free site survey') + telbtn()
    proof = PROOF if acts and key not in ('Careers',) else ''
    if im is None and key in HEROS:
        im, facts = HEROS[key]
    if not im:
        meta = f'<div class="pmeta"><p class="lede" data-in>{lede}</p><div class="acts" data-in>{acts}</div></div>' if (lede or acts) else ''
        return f'<section class="phero {"dk" if dark else "c-lt"}"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb" data-in>{cr}</nav><h1 class="ptitle">{L(*tl)}</h1>{meta}</div></section>'
    fx = ''.join(f'<div><b>{x}</b><span>{y}</span></div>' for x, y in (facts or []))
    return f'''<section class="ph2 dk"><div class="pbg" id="pbg"><img src="{img(im)}" alt="" fetchpriority="high"></div>
<div class="wrap pin"><nav class="crumbs" aria-label="Breadcrumb" data-in>{cr}</nav>
<div class="pbody"><h1 class="ptitle{' sm' if sum(len(x) for x in tl) > 30 else ''}">{L(*tl)}</h1>
<div class="pmeta"><p class="lede" data-in>{lede}</p><div class="acts" data-in>{acts}</div></div>{f'<div class="pproof" data-in>{proof}</div>' if proof else ''}
{f'<div class="pfacts" data-in>{fx}</div>' if fx else ''}</div></div></section>'''

def bleed(k, alt):
    return f'<div class="bleed" data-par><img src="{img(k)}" alt="{E(alt)}"></div>'

def accordion(items):
    return '<div class="acc">' + ''.join(f'<details><summary><span class="q">{q}</span>{f"<span class=m>{m}</span>" if m else ""}<i aria-hidden="true"></i></summary><div class="a"><div><div class="in">{a}</div></div></div></details>' for q, m, a in items) + '</div>'

# ---------- products index
rows = ''.join(f'<a class="cgt" href="category-{c["slug"]}.html"><div class="im"><img src="{img(c["img"])}" alt="{E(c["name"])}" loading="lazy"></div><div class="mt"><span>{len(c["products"])} products</span><span class="go">{AR}</span></div><h2>{c["name"]}</h2><p>{c["short"]}</p><p class="pl">{" · ".join(x["name"] for x in c["products"])}</p></a>' for c in CATS)
page('products.html', 'Products', 'Product catalogue of a warehouse racking and shelving company in Cyprus: six categories from pallet racking to mezzanine floors, each with products, specifications and quote requests.', 'products.html',
 phero([(None, 'Products')], ['Storage', 'systems<span class="r">.</span>'], 'Six families of storage, each sized to your building and stock. Pick a category, or let an engineer recommend one after a free survey.', btn('#form', 'Get a recommendation') + telbtn()) +
 f'<section class="sec tight"><div class="wrap"><div class="cg" data-rv>{rows}</div></div></section>')

# ---------- category + product pages
for ci, c in enumerate(CATS):
    cards = ''.join(f'''<a class="pc" href="product-{p["slug"]}.html"><div class="ph" data-clip><img src="{img(pimg(ci,i))}" alt="{E(p["name"])}" loading="lazy"></div><div class="t"><h3>{p["name"]}</h3><span class="go">{AR}</span></div><p>{p["short"]}</p><dl class="spec">{''.join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in p["spec"][:2])}</dl></a>''' for i, p in enumerate(c['products']))
    why = ''.join(f'<div class="fx"><h3>{a}</h3><p>{b}</p></div>' for a, b in c['why'])
    others = [o for o in CATS if o is not c]
    oth = ''.join(f'<a class="xr" href="category-{o["slug"]}.html"><div class="im"><img src="{img(o["img"])}" alt="" loading="lazy"></div><div class="tx"><span class="mt">{len(o["products"])} products</span><h3>{o["name"]}</h3><p>{o["short"]}</p></div><span class="go">{AR}</span></a>' for o in others)
    page(f'category-{c["slug"]}.html', c['name'], f'{c["name"]} from a Cyprus warehouse storage company: {c["short"]} Products, specifications and free site surveys.', 'products.html',
     phero([('products.html', 'Products'), (None, c['name'])], c['name'].split(' ', 1) if ' ' in c['name'] else [c['name']], c['intro'], btn('#form', 'Book a free site survey') + telbtn()) +
     f'''<section class="sec"><div class="wrap"><div class="g12" style="align-items:end;margin-bottom:clamp(40px,5vw,70px)"><h2 class="h2" style="grid-column:1/8">{L(f'{len(c["products"])} ways to', 'build it<span class="r">.</span>')}</h2><p class="lede" style="grid-column:9/13">Specifications are typical. Your engineer confirms exact loads and sizes at the survey.</p></div>
<div class="pgrid">{cards}</div></div></section>
<section class="sec dk"><div class="wrap"><h2 class="h2" style="margin-bottom:clamp(40px,5vw,70px)">{L('Why choose', c['name'].lower() + '<span class="r">.</span>')}</h2><div class="fxs" data-rv>{why}</div></div></section>
<section class="sec"><div class="wrap xl"><div class="xl-h"><h2 class="h2">{L('Other', 'systems<span class="r">.</span>')}</h2><p class="lede">Most warehouses combine two or three. An engineer can plan them together on one survey.</p><a class="ulink" href="products.html">All products {AR}</a></div><div class="xl-l" data-rv>{oth}</div></div></section>''')
    for pi, p in enumerate(c['products']):
        m0 = pimg(ci, pi)
        gal = [m0] + [k for k in ['detail', 'aisle', 'mezz', 'shelf', 'reach', 'canti'] if k != m0][:3]
        th = ''.join(f'<button type="button" class="{"on" if i == 0 else ""}" data-src="{img(k)}" data-alt="{E(p["name"])}, view {i + 1}" aria-label="Show image {i + 1}"><img src="{img(k)}" alt=""></button>' for i, k in enumerate(gal))
        rel = [q for q in c['products'] if q is not p]
        relc = ''.join(f'<a class="pc" href="product-{q["slug"]}.html"><div class="ph" style="aspect-ratio:4/3"><img src="{img(pimg(ci, c["products"].index(q)))}" alt="{E(q["name"])}" loading="lazy"></div><div class="t"><h3>{q["name"]}</h3><span class="go">{AR}</span></div><p>{q["short"]}</p></a>' for q in rel)
        relc += f'<a class="pc" href="category-{CATS[(ci + 1) % 6]["slug"]}.html"><div class="ph" style="aspect-ratio:4/3"><img src="{img(CATS[(ci + 1) % 6]["img"])}" alt="" loading="lazy"></div><div class="t"><h3>Explore {CATS[(ci + 1) % 6]["name"].lower()}</h3><span class="go">{AR}</span></div><p>{CATS[(ci + 1) % 6]["short"]}</p></a>'
        feat = ''.join(f'<li><span>{a}</span><span>{b}</span></li>' for a, b in p['feat'])
        page(f'product-{p["slug"]}.html', p['name'], f'{p["name"]}: {p["short"]} Specifications, gallery and quote request from a warehouse storage company in Cyprus.', 'products.html',
         f'''<section class="pd wrap c-lt">
<div class="gal"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span><a href="products.html">Products</a></span><span><a href="category-{c["slug"]}.html">{c["name"]}</a></span></nav>
<div class="ph main" data-clip><img id="galMain" src="{img(gal[0])}" alt="{E(p["name"])}"></div><div class="thumbs">{th}</div></div>
<div class="pinf"><p class="cat">In <a class="ul" href="category-{c["slug"]}.html">{c["name"]}</a></p><h1>{L(p["name"])}</h1><p class="lede">{p["short"]}</p>
<dl class="spec">{''.join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in p["spec"])}</dl>
<div class="acts">{btn('#form', 'Book a free site survey')}{telbtn()}</div>{PROOF}<p class="note">Typical values. Exact loads and sizes are confirmed at your free site survey.</p></div>
</section>
<section class="sec"><div class="wrap g12"><h2 class="h3" style="grid-column:1/4">{L('Overview')}</h2><div class="prose" style="grid-column:5/12">{''.join(f"<p>{x}</p>" for x in p["body"])}<h3>Included and optional</h3><ul class="feat">{feat}</ul></div></div></section>
<section class="sec tight" style="padding-top:0"><div class="wrap"><h2 class="h2" style="margin-bottom:clamp(36px,4vw,60px)">{L('Pairs well with')}</h2><div class="pgrid">{relc}</div></div></section>''')

# ---------- services
svc = ''.join(f'''<article class="g12" id="{s}" style="padding:clamp(50px,6vw,90px) 0;border-bottom:1px solid var(--line)">
<div style="grid-column:1/6"><div class="ph" data-clip data-par style="aspect-ratio:4/3"><img src="{img(k)}" alt="{E(t)}" loading="lazy" style="height:112%;margin-top:-6%"></div></div>
<div style="grid-column:7/13;display:grid;gap:22px;align-content:start"><h2 class="h2">{L(t)}</h2><p class="lede">{d}</p><ul class="feat">{''.join(f"<li><span>{x}</span><span></span></li>" for x in pts)}</ul><div>{btn('#form', 'Book a free site survey', 'b-ln')}</div></div></article>''' for s, t, d, pts, k in SERVICES)
steps = [('Survey', 'An engineer measures and studies how stock moves.'), ('Design', 'Scaled layouts, capacities and a fixed price.'), ('Install', 'Our own crews, phased around your deliveries.'), ('Inspect', 'Yearly checks keep it safe and insured.')]
page('services.html', 'Services', 'Services of a warehouse storage company in Cyprus: free site surveys and design, supply, installation by own crews, racking inspections, repairs, relocations and maintenance contracts.', 'services.html',
 phero([(None, 'Services')], ['From survey', 'to sign-off<span class="r">.</span>'], 'One team from the first measurement to the yearly inspection. Nothing falls between suppliers.', btn('#form', 'Book a free site survey') + telbtn()) +
 f'''<section class="sec dk" style="padding-top:0"><div class="wrap"><div class="tline" style="grid-template-columns:repeat(4,minmax(0,1fr))" data-rv>{''.join(f"<div><b>0{i + 1}</b><h3>{a}</h3><p>{b}</p></div>" for i, (a, b) in enumerate(steps))}</div></div></section>
<section class="sec tight"><div class="wrap"><div class="flt" style="margin-bottom:20px">{''.join(f'<a class="btn b-ln np" style="height:44px;font-size:15px" href="#{s}">{t}</a>' for s, t, *_ in SERVICES)}</div>{svc}</div></section>''')

# ---------- projects
pl = ''.join(f'<li data-img="{img(im)}"><img class="pth" src="{img(im)}" alt="{E(t)}" loading="lazy"><h3>{t}</h3><span data-h="System">{n}</span><span data-h="Sector">{sec}</span><span data-h="Location">{loc}</span></li>' for t, k, n, sec, loc, im, w in PROJECTS)
page('projects.html', 'Projects', 'Warehouse racking, mezzanine, shelving and cantilever projects installed for clients across Cyprus.', 'projects.html',
 phero([(None, 'Projects')], ['Built across', 'Cyprus<span class="r">.</span>'], 'Distribution centres, cold stores, merchants and stock rooms. A selection of the systems we have surveyed, supplied and installed for our clients.', btn('#form', 'Start your project') + telbtn()) +
 f'''<section class="sec tight"><div class="wrap"><div class="plh" aria-hidden="true"><span>Project</span><span>System</span><span>Sector</span><span>Location</span></div>
<ul class="plist" id="plist" data-rv>{pl}</ul><div class="pprev" id="pprev" aria-hidden="true"><img src="{img('aisle')}" alt=""></div><p class="pnote">Sample projects for layout. Replace with real client work before launch.</p></div></section>''')

# ---------- news
f0 = POSTS[0]
featured = f'<a class="feat-post" href="news-{f0[0]}.html"><div class="ph" data-clip><img src="{img(f0[4])}" alt="" loading="lazy"></div><div class="tx"><div class="pmet"><b>{f0[2]}</b><span>{f0[3]} read</span></div><h2>{f0[1]}</h2><p class="lede">{f0[5]}</p><p style="margin-top:24px"><span class="tl">Read the article {AR}</span></p></div></a>'
posts = ''.join(f'<a class="post" href="news-{s}.html"><div class="ph"><img src="{img(k)}" alt="" loading="lazy"></div><div class="pmet"><b>{c}</b><span>{m} read</span></div><h3>{t}</h3><p>{ex}</p></a>' for s, t, c, m, k, ex, _ in POSTS[1:])
page('news.html', 'News and guides', 'News and practical guides on warehouse racking, shelving, mezzanine floors and rack safety from a Cyprus storage company.', 'news.html',
 phero([(None, 'News')], ['News and', 'guides<span class="r">.</span>'], 'Practical advice on storage, safety and planning, written by the engineers who install it.', '', True) +
 f'<section class="sec tight"><div class="wrap">{featured}<div class="posts" style="margin-top:clamp(70px,8vw,120px)">{posts}</div></div></section>')
for i, (s, t, c, m, k, ex, body) in enumerate(POSTS):
    nxt = POSTS[(i + 1) % len(POSTS)]
    page(f'news-{s}.html', t, f'{t}. {ex}', 'news.html',
     phero([('news.html', 'News'), (None, c)], [t], ex, btn('#form', 'Talk to an engineer'), im=k, facts=[(c, 'Category'), (m, 'Reading time'), ('Engineers', 'Written by')]) +
     f'''<section class="sec"><div class="wrap art"><aside><a class="tl" href="news.html">← All articles</a><span>{c} · {m} read</span></aside><div class="prose">{''.join(f"<p>{x}</p>" for x in body)}<p><a href="#form">Talk to an engineer about your warehouse</a>.</p></div></div></section>
<section class="sec tight" style="padding-top:0"><div class="wrap"><a class="row" href="news-{nxt[0]}.html"><h3>{nxt[1]}</h3><p>Next article</p><div class="th"><img src="{img(nxt[4])}" alt="" loading="lazy"></div></a></div></section>''')

# ---------- about
page('about.html', 'About us', 'About a Cyprus warehouse racking and shelving company based in Ypsonas, Limassol: who they are, how they work, values and milestones.', 'about.html',
 phero([(None, 'About')], ['Built on', 'steel and', 'straight answers<span class="r">.</span>'], 'A Limassol company that surveys, designs, supplies, installs and inspects warehouse storage across Cyprus.', btn('contact.html', 'Talk to us') + btn('projects.html', 'See our work', 'b-ln')) +
 f'''<section class="sec"><div class="wrap g12"><h2 class="h2" style="grid-column:1/6">{L('One team,', 'start to', 'finish<span class="r">.</span>')}</h2><div class="prose" style="grid-column:7/13"><p>Phil Andreou began fitting shelving for local businesses in Limassol and grew into a full warehouse storage provider. Today the same team surveys your building, designs the layout, supplies the steel, installs it with our own crews and comes back every year to inspect it.</p><p>We work with distribution centres, cold stores, builders’ merchants, retailers and workshops across Cyprus. Most of our work comes from customers who call us again when they grow.</p><p class="pnote">Company history is placeholder text for layout. Replace with the real story before launch.</p></div></div></section>
<section class="sec dk"><div class="wrap"><div class="stats" data-rv><div class="stat"><b><span data-c="35">35</span>+</b><span>Years in storage systems</span></div><div class="stat"><b><span data-c="1200">1,200</span>+</b><span>Projects across Cyprus</span></div><div class="stat"><b><span data-c="18">18</span></b><span>People in the team</span></div><div class="stat"><b><span data-c="5">5</span></b><span>Districts covered</span></div></div><p class="pnote" style="color:#8b8e93">Figures are placeholders for layout.</p>
<h2 class="h2" style="margin:clamp(90px,10vw,150px) 0 clamp(40px,5vw,70px)">{L('How we got here')}</h2>
<div class="tline" data-rv><div><b>1990</b><h3>First shelving jobs</h3><p>Fitting stock rooms for Limassol shops.</p></div><div><b>2003</b><h3>Pallet racking</h3><p>First distribution centre installation.</p></div><div><b>2010</b><h3>Ypsonas base</h3><p>Warehouse and stock in the industrial area.</p></div><div><b>2016</b><h3>Inspections</h3><p>Yearly rack inspections for any make.</p></div><div><b>Today</b><h3>All of Cyprus</h3><p>Projects from Paphos to Famagusta.</p></div></div><p class="pnote" style="color:#8b8e93">Dates are placeholders for layout.</p></div></section>
<section class="sec"><div class="wrap"><h2 class="h2" style="margin-bottom:clamp(40px,5vw,70px)">{L('What we stand by')}</h2><div class="fxs" data-rv>
<div class="fx"><h3>Fixed prices</h3><p>The quote after the survey is the price you pay, with a dated programme.</p></div>
<div class="fx"><h3>Our own crews</h3><p>The people who install your system work for us, not a subcontractor.</p></div>
<div class="fx"><h3>Safety on paper</h3><p>Load notices, drawings and inspection reports your insurer can rely on.</p></div>
<div class="fx"><h3>We come back</h3><p>Yearly inspections and fast repairs for as long as the racking stands.</p></div></div></div></section>''')

# ---------- stores
stores = [('Ypsonas head office and warehouse', '4 Alpeon Street, Ayios Sylas Industrial Area, 4193 Ypsonas, Limassol', 'aisle', False, 'https://www.google.com/maps/search/?api=1&query=4+Alpeon+Street+Ypsonas+Limassol'),
          ('Nicosia showroom', 'Address to be confirmed', 'shelf', True, ''),
          ('Larnaca trade counter', 'Address to be confirmed', 'canti', True, '')]
hrs = '<dl class="hours"><dt>Monday to Friday</dt><dd>08:00 to 17:00</dd><dt>Saturday</dt><dd>By appointment</dd><dt>Sunday</dt><dd>Closed</dd></dl>'
st = ''.join(f'''<article class="store"><div class="ph" data-clip><img src="{img(k)}" alt="{E(n)}" loading="lazy"></div><div class="tx">{'<span class="badge ph-b">Placeholder location</span>' if ph else '<span class="open-now" data-open><i></i><b>Open now</b></span>'}<h2>{L(n)}</h2><p class="lede">{a}</p>{hrs}
<div style="display:flex;gap:12px;flex-wrap:wrap">{btn(m, 'Get directions') if m else ''}{telbtn()}</div></div></article>''' for n, a, k, ph, m in stores)
page('stores.html', 'Our stores', 'Store and office locations of a warehouse racking company in Cyprus, with addresses, opening hours, directions and phone numbers.', 'stores.html',
 phero([(None, 'Our stores')], ['Come and', 'see the steel<span class="r">.</span>'], 'See systems in person at our Ypsonas showroom, talk through a layout or collect stock. Monday to Friday, 08:00 to 17:00.', btn('#form', 'Book a visit') + telbtn()) +
 f'<section class="sec tight"><div class="wrap">{st}<p class="pnote">Only the Ypsonas address is confirmed. The other two locations are placeholders for layout.</p></div></section>')

# ---------- contact
needs = ['Pallet racking', 'Mezzanine floor', 'Shelving', 'Cantilever', 'Drive-in', 'Inspection', 'Something else']
chips = ''.join(f'<label><input type="checkbox" name="need" value="{n}"><span>{n}</span></label>' for n in needs)
areas = ''.join(f'<option>{x}</option>' for x in ['Limassol', 'Nicosia', 'Larnaca', 'Paphos', 'Famagusta'])
page('contact.html', 'Contact us', 'Contact page for a warehouse storage company in Cyprus: enquiry form for site surveys and quotes, phone, email, address and opening hours.', 'contact.html',
 phero([(None, 'Contact')], ['Let’s talk', 'storage<span class="r">.</span>'], 'Tell us what you store and where. An engineer replies within one working day.', 'x') +
 f'''<section class="ct dk ctc" id="enquiry"><div class="wrap"><div class="ctg">
<div class="cleft">
<h2 class="cth">{L('Send an', 'enquiry<span class="r">.</span>')}</h2>
<p class="clede">Questions, quotes, spare parts or a site visit. Write to us here and the right person replies within one working day.</p>
<ul class="nxt cinf"><li><small>Phone</small><span><a href="tel:+35725865000">+357 25 865 000</a></span></li><li><small>Email</small><span><a href="mailto:info@phil-andreou.com">info@phil-andreou.com</a></span></li><li><small>Visit</small><span>4 Alpeon Street, Ayios Sylas Industrial Area, 4193 Ypsonas, Limassol</span></li><li><small>Hours</small><span>Monday to Friday, 08:00 to 17:00</span></li></ul>
<p class="cmore"><a class="ul" href="stores.html">Opening hours and directions</a><a class="ul" href="careers.html">Looking for a job? See careers</a></p>
</div>
<form class="frm" id="eform" novalidate>
<fieldset class="fs on"><legend>What is it about?</legend><div class="chips">{chips}</div></fieldset>
<fieldset class="fs on"><legend class="sr">Your details</legend>
<div class="f2"><div class="fld"><label for="eName">Name</label><input id="eName" autocomplete="name"></div><div class="fld"><label for="eCo">Company</label><input id="eCo" autocomplete="organization"></div></div>
<div class="f2"><div class="fld"><label for="eTel">Phone</label><input id="eTel" type="tel" autocomplete="tel"></div><div class="fld"><label for="eMail">Email</label><input id="eMail" type="email" autocomplete="email"></div></div>
<div class="fld"><label for="eLoc">Where is the site?</label><select id="eLoc">{areas}<option>Outside Cyprus</option></select></div>
<div class="fld"><label for="eMsg">Your message</label><textarea id="eMsg" placeholder="What you store, the size of the space, any deadlines"></textarea></div>
<label class="chk"><input type="checkbox" id="eOk"><span>I agree to Phil Andreou contacting me about this enquiry, as described in the <a class="ul" href="privacy.html">privacy policy</a>.</span></label></fieldset>
<div class="fs ok" id="eDone" tabindex="-1"><h3 id="eT">Enquiry received.</h3><p id="eP">We will reply within one working day.</p><p class="mono" style="margin-top:20px;font-size:11px">Design preview: the form is not connected, nothing was sent.</p></div>
<p class="err" id="eErr" role="alert"></p>
<div class="fnv" id="enav"><span class="fnote">We reply within 1 working day.</span><button class="btn b-red" type="submit">Send enquiry<span class="o">{AR}</span></button></div>
</form>
</div></div></section>''')

# ---------- careers
jobs = accordion([(t, f'{d} · {loc} · {ty}', f'<p>{s}</p><ul class="feat">' + ''.join(f'<li><span>{r}</span><span></span></li>' for r in req) + f'</ul><div>{btn("#apply", "Apply for this role")}</div>') for t, d, loc, ty, s, req in JOBS])
page('careers.html', 'Careers', 'Careers at a warehouse racking and shelving company in Limassol, Cyprus: open roles for installers, sales engineers and stores staff, with an application form.', '',
 phero([(None, 'Careers')], ['Build the', 'warehouses', 'of Cyprus<span class="r">.</span>'], 'Installers, engineers and stores staff who like to see their work standing at the end of the day.', btn('#roles', 'See open roles') + btn('#apply', 'Send your CV', 'b-ln')) +
 f'''<section class="sec"><div class="wrap"><h2 class="h2" style="margin-bottom:clamp(40px,5vw,70px)">{L('Why join us')}</h2><div class="fxs" data-rv>
<div class="fx"><h3>Steady work</h3><p>Projects all year across Cyprus, not seasonal contracts.</p></div>
<div class="fx"><h3>Training</h3><p>Working at height, MEWP and forklift training paid for.</p></div>
<div class="fx"><h3>Own crews</h3><p>You work with the same team, not a rotating list of subcontractors.</p></div></div></div></section>
<section class="sec" id="roles" style="padding-top:0"><div class="wrap g12"><h2 class="h2" style="grid-column:1/5">{L('Open roles')}</h2><div style="grid-column:6/13">{jobs}<p class="pnote">Roles are sample content for layout.</p></div></div></section>
<section class="sec dk" id="apply"><div class="wrap g12"><div class="sp-l" style="grid-column:1/5"><h2 class="h2">{L('Apply')}</h2><p class="lede" style="margin-top:24px">No role that fits? Send your CV anyway. We keep applications on file for twelve months.</p></div>
<form class="lform sp-r" style="grid-column:6/13" novalidate>
<div class="f2"><div class="fld"><label for="jN" style="color:#8b8e93">Name</label><input id="jN" required data-msg="Please add your name." style="border-color:var(--dl)"></div><div class="fld"><label for="jE" style="color:#8b8e93">Email</label><input id="jE" type="email" required data-msg="Please add a valid email." style="border-color:var(--dl)"></div></div>
<div class="f2"><div class="fld"><label for="jT" style="color:#8b8e93">Phone</label><input id="jT" type="tel" style="border-color:var(--dl)"></div><div class="fld"><label for="jR" style="color:#8b8e93">Role</label><select id="jR" style="border-color:var(--dl)">{''.join(f"<option style='color:#000'>{j[0]}</option>" for j in JOBS)}<option style="color:#000">Open application</option></select></div></div>
<div class="fld"><label for="jF" style="color:#8b8e93">CV (PDF or Word)</label><input id="jF" type="file" accept=".pdf,.doc,.docx" style="border-color:var(--dl)"></div>
<div class="fld"><label for="jM" style="color:#8b8e93">A few words about you</label><textarea id="jM" style="border-color:var(--dl)"></textarea></div>
<label class="chk" style="color:#8b8e93"><input type="checkbox" required data-msg="Please accept the privacy policy."><span>I agree to my application being kept for twelve months, as described in the <a class="ul" href="privacy.html" style="color:#fff">privacy policy</a>.</span></label>
<p class="err" role="alert"></p>
<div><button class="btn b-red" type="submit">Send application<span class="o">{AR}</span></button></div>
<div class="sent" tabindex="-1"><h3>Application received.</h3><p class="lede">We will be in touch if your experience matches a role.</p><small style="color:#8b8e93">Design preview: this form is not connected yet, so nothing was sent.</small></div>
</form></div></section>''')

# ---------- legal
LEGAL = {
 'privacy': ('Privacy policy', [
  ('who-we-are', 'Who we are', ['Phil Andreou Warehouse &amp; Shelving Solution Providers, 4 Alpeon Street, Ayios Sylas Industrial Area, 4193 Ypsonas, Limassol, Cyprus, is the controller of the personal data described in this policy. Contact: info@phil-andreou.com, +357 25 865 000.']),
  ('what-we-collect', 'What we collect', ['When you send an enquiry or application we collect the details you give us: name, company, email, phone, site location and your message, and for job applications your CV.', 'When you browse the site we collect technical data such as your IP address, browser and pages viewed, as described in our <a href="cookies.html">cookies policy</a>.']),
  ('why', 'Why we use it', ['To reply to enquiries and prepare quotes (steps taken at your request before a contract).', 'To deliver and support the systems we install (performance of a contract).', 'To assess job applications (your consent and our legitimate interest in recruiting).', 'To keep the website secure and working (legitimate interest).']),
  ('sharing', 'Who we share it with', ['We do not sell personal data. We share it only with service providers who help us run the business, such as email and hosting providers, under contracts that protect it, and with authorities where the law requires.']),
  ('retention', 'How long we keep it', ['Enquiries that do not become projects: up to 24 months. Customer records: as long as required by Cypriot tax and accounting law. Job applications: 12 months.']),
  ('rights', 'Your rights', ['You can ask to access, correct, delete or move your data, object to or restrict how we use it, and withdraw consent at any time. Email info@phil-andreou.com.', 'You can also complain to the Office of the Commissioner for Personal Data Protection in Cyprus.']),
  ('changes', 'Changes', ['We will post any changes to this policy on this page with a new date.'])]),
 'terms': ('Terms and conditions', [
  ('use', 'Use of this website', ['By using this website you accept these terms. The content is for general information and may change without notice.']),
  ('quotes', 'Quotes and specifications', ['Prices, loads and dimensions on this site are indicative. A binding offer is only made in a written quotation following a site survey.']),
  ('ip', 'Intellectual property', ['Text, images, drawings and the Phil Andreou name and mark belong to Phil Andreou or its licensors. Do not copy them without written permission.']),
  ('liability', 'Liability', ['We take care to keep this site accurate but do not guarantee it is complete or error free. To the extent the law allows, we are not liable for loss arising from use of the site.']),
  ('links', 'Links to other sites', ['We are not responsible for the content of external sites we link to.']),
  ('law', 'Governing law', ['These terms are governed by the laws of the Republic of Cyprus, and the courts of Cyprus have jurisdiction.'])]),
 'cookies': ('Cookies policy', [
  ('what', 'What cookies are', ['Cookies are small files a website stores in your browser to make it work or to understand how it is used.']),
  ('which', 'Cookies we use', ['Strictly necessary: keep the site secure and remember your cookie choice. These cannot be switched off.', 'Analytics (only with your consent): help us see which pages are useful, using aggregated data.']),
  ('control', 'Your choices', ['You can change your choice at any time from the cookie settings link in the footer, or block cookies in your browser settings. Blocking necessary cookies may stop parts of the site working.']),
  ('contact', 'Contact', ['Questions about cookies: info@phil-andreou.com.'])]),
}
for slug, (title, secs) in LEGAL.items():
    toc = ''.join(f'<a href="#{i}">{h}</a>' for i, h, _ in secs)
    body = ''.join(f'<h2 id="{i}">{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for i, h, ps in secs)
    page(f'{slug}.html', title, f'{title} for a warehouse storage company in Cyprus.', '',
     phero([(None, title)], [title], 'Last updated 8 December 2026', '', False) +
     f'<section class="sec tight" style="padding-top:0"><div class="wrap legalp"><nav class="toc" aria-label="On this page">{toc}</nav><div class="prose"><div class="notice"><b>Template text.</b><span>Have this reviewed by a lawyer before launch.</span></div>{body}</div></div></section>')
print('built')
