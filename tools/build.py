"""Builds the Lumecrest website into ../site.   Run:  python tools/build.py
Edit contact details, page text and fabrics here (fabrics live in fabrics.py)."""
import json,html,os,sys
sys.dont_write_bytecode=True
from fabrics import HONEY,ROLLER,ZEBRA
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','site')
PHONE,PHONE2,EMAIL='587-577-5817','647-978-4715','lumecrestwc@gmail.com'
SITE_URL='https://njibrian-bot.github.io/lumecrest/'  # change this when you have your own domain
tel=lambda p:'tel:+1'+p.replace('-','')
FAB=json.load(open(os.path.join(HERE,'fabric-colours.json')))
E=lambda s:html.escape(s,quote=True)
NAV=[('honeycomb.html','Honeycomb'),('roller.html','Roller'),('zebra.html','Zebra'),('measuring.html','Measuring')]
LD=json.dumps({"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"Lumecrest Window Coverings","slogan":"Light by Design","telephone":"+1-"+PHONE,"email":EMAIL,"address":{"@type":"PostalAddress","addressLocality":"High River","addressRegion":"AB","addressCountry":"CA"},"areaServed":["Calgary","High River"]})
def page(file,title,desc,body,tray=False,cta=True):
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==file else ""}>{t}</a>' for h,t in NAV)
    c=f'''<section class="band cream cta"><div><h2>Tell us about your windows</h2><p class="lead">Rough sizes are enough to start a quote.</p></div>
<div class="acts"><a class="btn dark" href="quote.html">Get a quote</a><a class="btn line" href="{tel(PHONE)}">Call {PHONE}</a></div></section>''' if cta else ''
    t='<dialog id="big" aria-labelledby="bigname"><img id="bigimg" alt=""><div><p id="bigrange"></p><h2 id="bigname"></h2><p id="bigsub"></p><button class="btn dark" type="button" id="bigadd"></button><p class="hint">Screen colours are approximate. Ask us for a sample before you order.</p><div class="pn"><button class="chip" type="button" id="prev">Previous</button><button class="chip" type="button" id="next">Next</button></div></div><button type="button" id="bigx" aria-label="Close">×</button></dialog><div class="tray" hidden><span role="status"></span><a class="btn" href="quote.html">Use these in my quote</a></div>' if tray else ''
    doc=f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#082d22">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{SITE_URL}assets/img/share.jpg">
<link rel="icon" href="assets/img/icon-32.png"><link rel="apple-touch-icon" href="assets/img/icon-180.png">
<link rel="preload" href="assets/fonts/marcellus.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<script type="application/ld+json">{LD}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="brand" href="index.html" aria-label="Lumecrest Window Coverings, home"><img src="assets/img/mark.webp" width="315" height="200" alt=""><img src="assets/img/wordmark.webp" width="703" height="130" alt="Lumecrest Window Coverings"></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main">{nav}<a class="btn" href="quote.html">Get a quote</a></nav></header>
<main id="main">
{body}
{c}</main>
{t}
<footer><div><img src="assets/img/logo.webp" width="539" height="240" alt="Lumecrest Window Coverings" loading="lazy"><p>Light by Design. Custom honeycomb, roller and zebra blinds for homes in Calgary and High River, Alberta.</p></div>
<div><b>Collections</b><a href="honeycomb.html">Honeycomb blinds</a><a href="roller.html">Roller blinds</a><a href="zebra.html">Zebra blinds</a><a href="measuring.html">Measuring and care</a></div>
<div><b>Contact</b><a href="{tel(PHONE)}">{PHONE}</a><a href="{tel(PHONE2)}">{PHONE2}</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>High River, Alberta</span></div>
<p class="fine">Options vary by collection and size. Screen colours are approximate, so please check a fabric sample before you order. © 2026 Lumecrest Window Coverings</p></footer>
<script src="assets/site.js"></script>
</body>
</html>'''
    open(os.path.join(OUT,file),'w',encoding='utf-8',newline='\n').write(doc)

def img(n,alt,w,h,extra='loading="lazy"'): return f'<img src="assets/img/{n}.webp" alt="{E(alt)}" width="{w}" height="{h}" {extra}>'
def library(kind,groups,keys,intro):
    chips=''.join(f'<button class="chip" type="button" data-k="{E(k)}" aria-pressed="{"true" if k=="all" else "false"}">{E(l)}</button>' for k,l in [('all','All fabrics')]+keys)
    o=''
    for G in groups:
        k=G['id'] if kind=='Honeycomb' else G['light']
        o+=f'<section class="fg" data-k="{E(k)}" id="{G["id"]}"><h3>{E(G["title"])}{"" if kind=="Honeycomb" else " · "+G["light"].lower()}</h3>'
        if G.get('note'): o+=f'<p>{E(G["note"])}</p>'
        if G.get('spec'): o+='<dl class="spec">'+''.join(f'<div><dt>{a}</dt><dd>{E(b)}</dd></div>' for a,b in G['spec'].items())+'</dl>'
        o+='<div class="sw">'
        for _,items in G['src']:
            for it in items:
                if not it: continue
                code,name,light=it; f=FAB[G['id']+'/'+code]['file']; sub=' · '.join(x for x in ((code if name else ''),light) if x)
                val=f'{kind}: {code}'+(f' {name}' if name else '')+(f' ({light.lower()})' if light else '')
                o+=f'<div class="fb"><button class="zoom" type="button" aria-label="Enlarge {E(name or code)}"><img src="assets/fabric/{f}" alt="" width="240" height="240" loading="lazy">{E(name or code)}'+(f'<small>{sub}</small>' if sub else '')+f'</button><button class="add" type="button" aria-pressed="false" aria-label="Add {E(name or code)} to my shortlist" data-f="{E(val)}"></button></div>'
        o+='</div></section>'
    return f'<section class="band" id="fabrics"><h2>Fabric library</h2><p class="lead">{intro} Tap a fabric to see it larger, or tap + to shortlist it for your quote.</p><div class="chips">{chips}</div>{o}</section>'

# ---------- home ----------
def vf(gid,code,name,light): return [code,name,FAB[gid+'/'+code]['color'],light]
VIZ={'zebra':[vf('matte','RRT5104','Matte Coffee','Room darkening'),vf('matte','RRT5105','Matte Ivory','Room darkening'),vf('minimalist','DAB2401','Pure White','Light filtering'),vf('alpine','RRT2108','Alpine Mocha','Light filtering'),vf('matte','RRT5102','Matte Slate Grey','Room darkening'),vf('matte','RRT5110','Matte Black','Room darkening')],
'honeycomb':[vf('h38','YX3812','Cream','Light filtering'),vf('h38','YX3815','Grey','Light filtering'),vf('h38','YX3814','Blue','Light filtering'),vf('h38','YX3822','Dusk Blue','Blackout'),vf('h38','YX3821','Cocoa','Blackout'),vf('h38','YX3852','Charcoal','Blackout')],
'roller':[vf('bouvardia','A1208','Oat','Blackout'),vf('scrummy','A1201','Fabric Pearl','Blackout'),vf('bouvardia','A1209','Flax','Blackout'),vf('bouvardia','A1211','Slate','Blackout'),vf('bermuda','A1472','Dune','Light filtering'),vf('solar3','A3105','Black 3% screen','Solar screen')]}
cmp=[('Best at','Holding heat in: the cells trap air','A flat, simple look in almost any room','Changing light and privacy through the day'),
('Fabrics','Light filtering, blackout','Light filtering, blackout, solar screen','Light filtering, room darkening'),
('For bedrooms','Blackout fabric','Blackout fabric','Room-darkening fabric'),
('For big sunny windows','1 1/2" cells suit larger openings','Solar screen cuts glare and keeps the view','Partly closed bands soften the sun'),
('Sizes and shapes','Skylights and door frames','Up to 113" wide in most fabrics','Up to 113" wide, 149" high')]
rows=''.join(f'<tr><th scope="row">{a}</th><td data-l="Honeycomb">{b}</td><td data-l="Roller">{c}</td><td data-l="Zebra">{d}</td></tr>' for a,b,c,d in cmp)
faq=[('Will blackout blinds make my room completely dark?','Blackout fabric blocks light through the material, but some light can still come in around the edges. An outside mount that overlaps the opening reduces that. Tell us it is for a bedroom and we will quote with that in mind.'),
('Can people see in at night?','It depends on the fabric. Solar screens and sheer zebra bands give daytime screening, but may not give privacy after dark with the lights on. For full night privacy, choose blackout or close the zebra bands.'),
('Do you have cordless or motorized blinds?','Yes, where the blind type and size allow. If children use the room, ask us about cordless options first.'),
('Do I have to measure the windows myself?','Rough sizes are enough for a first quote. Our <a href="measuring.html">measuring guide</a> shows how to take exact ones, and we confirm measurements with you before anything is ordered.'),
('Is there a warranty?','Our blinds come with a 1-year product warranty. Ask us for the terms with your quote.'),
('Which areas do you serve?','We are based in High River and work with homes there and in Calgary. If you live nearby, call and ask.')]
page('index.html','Custom Blinds in Calgary & High River | Lumecrest Window Coverings','Custom honeycomb, roller and zebra blinds for homes in Calgary and High River, Alberta. Over 160 fabrics, made to your window measurements. Request a quote.',f'''
<section class="hero"><div><h1>Custom blinds for Calgary and High River homes</h1><p class="lead">Honeycomb, roller and zebra blinds, made to your window’s measurements in more than 160 fabrics.</p>
<div class="acts"><a class="btn" href="quote.html">Get a quote</a><a class="btn line" href="#collections">See the collections</a></div><small>Or call <a href="{tel(PHONE)}">{PHONE}</a></small></div>
<div class="viz"><div class="shot"><div class="stage zebra" style="--c:#a39482;--h:.62;--t:0;--o:1;--dim:.2"><div class="view"></div><div class="blind"><i></i><i></i><b></b></div><div class="val"></div><img src="assets/img/room.webp" alt="Living room window with a blind you can change using the controls below" width="1254" height="1254" fetchpriority="high"></div></div>
<div class="ctl"><fieldset class="seg" aria-label="Blind type"><label><input type="radio" name="type" value="zebra" checked>Zebra</label><label><input type="radio" name="type" value="honeycomb">Honeycomb</label><label><input type="radio" name="type" value="roller">Roller</label></fieldset>
<div class="sl"><label>Lower the blind<input type="range" id="height" min="5" max="100" value="62"></label><label id="bandwrap">Close the bands<input type="range" id="bands" min="0" max="100" value="0"></label></div>
<fieldset class="dots" aria-label="Fabric colour"></fieldset><div class="pick"><span id="fabname" aria-live="polite"></span><br><button type="button" id="save">Save this fabric for my quote</button></div></div></div></section>
<script type="application/json" id="viz-data">{json.dumps(VIZ)}</script>
<section class="band" id="collections"><h2>Three collections, each made to measure</h2>
<div class="trio"><a href="honeycomb.html">{img('honeycomb-tall','Grey honeycomb blinds on two living room windows',516,747)}<h3>Honeycomb blinds</h3><p>Cells that trap air to help insulate your windows. Light-filtering and blackout fabrics.</p><span>Explore honeycomb</span></a>
<a href="roller.html">{img('roller-tall','White roller blinds on tall windows beside an armchair',582,777)}<h3>Roller blinds</h3><p>One flat sheet of fabric with a slim profile. Blackout, light-filtering and solar screen.</p><span>Explore roller</span></a>
<a href="zebra.html">{img('zebra-tall','White zebra blinds above a wooden desk',516,688)}<h3>Zebra blinds</h3><p>Sheer and solid bands that slide past each other to set your light and privacy.</p><span>Explore zebra</span></a></div></section>
<section class="band cream"><h2>Which blind suits your room?</h2><div class="tw"><table class="cmp"><thead><tr><td style="border:0"></td><th scope="col">Honeycomb</th><th scope="col">Roller</th><th scope="col">Zebra</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section class="band green"><div class="split"><div><h2>The Lumecrest difference</h2><dl class="facts"><div><dt>Made to measure</dt><dd>Every blind is sized to your window.</dd></div><div><dt>Refined selection</dt><dd>Fabrics, colours and coordinated finishes.</dd></div><div><dt>Personal service</dt><dd>Guidance from the first swatch to the final order.</dd></div><div><dt>Effortless control</dt><dd>Cordless and motorized options, where available.</dd></div><div><dt>1-year product warranty</dt><dd>Ask us for the terms.</dd></div></dl></div>{img('roller-detail','Close view of a linen-look roller blind',915,762)}</div></section>
<section class="band"><h2>How to get your quote</h2><ol class="steps"><li><h3>Share your needs</h3>Tell us about your windows and what you want from them.</li><li><h3>Select your style</h3>Choose the fabric, finish and control, with our help if you want it.</li><li><h3>Receive your quote</h3>We confirm measurements and order details with you.</li></ol></section>
<section class="band cream"><div class="faq"><h2>Common questions</h2><div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)}</div></div></section>
<section class="band green cta"><div><h2>Based in High River, serving Calgary</h2><p class="lead">Tell us about your windows. Rough sizes are enough to start.</p></div><div class="acts"><a class="btn" href="quote.html">Get a quote</a><a class="btn line" href="{tel(PHONE)}">Call {PHONE}</a></div></section>''',cta=False)

# ---------- honeycomb ----------
def cells(mm):
    s=mm*2.4; n=int(230/s)+1; b=''
    for i in range(n):
        y=i*s; x=150-s*.42
        b+=f'<path d="M0 {y}H{x}L{x-s*.3} {y+s/2}L{x} {y+s}H0Z" fill="#cdb99b"/><path d="M0 {y+s/2}H{x-s*.3}L{x} {y+s}H0Z" fill="#b39c7b"/><path d="M{x-s*.13} {y}H{x+s*.13}L{x+s*.34} {y+s*.5}L{x+s*.13} {y+s}H{x-s*.13}L{x-s*.34} {y+s*.5}Z" fill="#fffaf0" stroke="#8b7554" stroke-width="2"/>'
    return f'<svg viewBox="0 0 260 220" role="img" aria-label="{mm} mm honeycomb cells, drawn to scale"><rect width="260" height="220" fill="#f6efe2"/>{b}<path d="M185 8v{s}M179 8h12M179 {8+s}h12" stroke="#082d22" stroke-width="2"/><text x="198" y="{8+s/2+6}" font-size="17" font-family="Figtree,sans-serif" fill="#14241e">{mm} mm</text></svg>'
page('honeycomb.html','Honeycomb Blinds Calgary & High River | Lumecrest','Insulating honeycomb (cellular) blinds in Calgary and High River. Three cell sizes, light-filtering and blackout fabrics, cordless and motorized options, skylight blinds.',f'''
<section class="ph"><div><h1>Honeycomb blinds</h1><p class="lead">Rows of fabric cells hold a layer of air against the glass, which can help reduce heat transfer in winter and summer.</p><div class="acts"><a class="btn" href="quote.html?type=honeycomb">Get a quote</a><a class="btn line" href="#fabrics">See fabrics</a></div></div>{img('honeycomb-wide','Grey honeycomb blinds in a sunlit living room',813,570,'')}</section>
<section class="band"><h2>Pick a cell size</h2><p class="lead">Cell size sets how fine or bold the pleats look. These are drawn to the same scale.</p><div class="cols"><figure>{cells(16)}<h3>5/8" compact</h3><p>Fine, close pleats. For smaller windows or a discreet look.</p></figure><figure>{cells(25)}<h3>1" versatile</h3><p>Medium pleats. The all-round choice for most standard windows.</p></figure><figure>{cells(38)}<h3>1 1/2" bold</h3><p>Broad pleats. For larger openings or a stronger statement.</p></figure></div><p class="note">Cell size describes the profile, not the mounting depth. We confirm the dimensions of your model before you order.</p></section>
<section class="band cream"><div class="split">{img('honeycomb-cells','Side view of cream honeycomb fabric showing the open cells',1536,1024)}<div><h2>Your options</h2><dl class="facts"><div><dt>Light-filtering fabric</dt><dd>Softens daylight. Privacy varies with the fabric and indoor lighting.</dd></div><div><dt>Blackout fabric</dt><dd>Blocks light through the fabric. Some light can enter at the edges.</dd></div><div><dt>Cordless</dt><dd>Push or pull the bottom rail to any height.</dd></div><div><dt>Motorized</dt><dd>Open, close and stop by remote, on compatible sizes.</dd></div><div><dt>Frame-mounted 5/8" blinds</dt><dd>Sit inside the window frame. Frames come in white, grey, coffee and wood finishes.</dd></div></dl></div></div></section>
<section class="band green"><div class="split"><div><h2>Skylights, balconies and greenhouses</h2><p class="lead">Skylight honeycomb blinds run in side tracks to cover overhead and angled glass. The blackout fabric helps block UV, and the materials resist water and mould.</p><div class="acts"><a class="btn" href="#hsky">See skylight fabrics</a></div></div>{img('honeycomb-skylight','Dark honeycomb blinds covering the glass roof of a sunroom',543,773)}</div></section>
{library('Honeycomb',HONEY,[('h16','5/8"'),('h25','1"'),('h38','1 1/2"'),('hsky','Skylight')],'Every colour by cell size.')}''',tray=True)

# ---------- roller ----------
def weave(p):
    s=22; o=s*(p/100)**.5; r=''.join(f'<rect x="{x*s+(s-o)/2:.1f}" y="{y*s+(s-o)/2:.1f}" width="{o:.2f}" height="{o:.2f}"/>' for x in range(12) for y in range(8))
    return f'<svg viewBox="0 0 264 176" role="img" aria-label="Weave with {p}% open area, drawn to scale"><rect width="264" height="176" fill="#3a3f3c"/><g fill="#fff3c9">{r}</g></svg>'
page('roller.html','Roller Blinds Calgary & High River | Lumecrest','Custom roller blinds in Calgary and High River. Blackout, light-filtering and solar screen fabrics with cordless and motorized options. See every fabric and specification.',f'''
<section class="ph"><div><h1>Roller blinds</h1><p class="lead">A single sheet of fabric that rolls out of sight. Choose the fabric for how much light and view you want to keep.</p><div class="acts"><a class="btn" href="quote.html?type=roller">Get a quote</a><a class="btn line" href="#fabrics">See fabrics</a></div></div>{img('roller-wide','White roller blinds behind a cream sectional sofa',837,535,'')}</section>
<section class="band"><h2>Start with the light</h2><div class="cols"><div><h3>Blackout</h3><p>High privacy. Blocks light through the fabric. For bedrooms and media rooms.</p></div><div><h3>Light filtering</h3><p>Soft, diffused daylight. For living areas, kitchens and bright everyday rooms.</p></div><div><h3>Solar screen</h3><p>Cuts glare while you still see outside. For large windows, offices and sunny rooms.</p></div></div></section>
<section class="band cream"><h2>Solar screen: how open should the weave be?</h2><p class="lead">The openness factor is the share of the fabric that is open. The holes below are drawn to scale.</p><div class="cols"><figure>{weave(1)}<h3>1% open</h3><p>The tightest weave. Strongest glare control, least view. For high-glare windows.</p></figure><figure>{weave(3)}<h3>3% open</h3><p>Balanced view and glare control. For living and work areas with regular sun.</p></figure><figure>{weave(5)}<h3>5% open</h3><p>The most view and daylight, with less glare control. For rooms where the outlook matters.</p></figure></div><p class="note">Solar screens may not give privacy at night when your lights are on.</p></section>
<section class="band"><div class="split">{img('roller-detail','Linen-look roller blind with a fabric-wrapped roll and slim bottom rail',915,762)}<div><h2>Hardware and control</h2><dl class="facts"><div><dt>Top of the blind</dt><dd>Exposed roll, aluminium valance or fabric-wrapped valance.</dd></div><div><dt>Bottom rail</dt><dd>Flat, or wrapped in the blind’s own fabric.</dd></div><div><dt>Control</dt><dd>Cordless or motorized on compatible systems and sizes. We confirm what fits your window with the quote.</dd></div></dl></div></div></section>
{library('Roller',ROLLER,[(x,x) for x in('Blackout','Light filtering','Solar screen')],'Twelve fabric ranges with their specifications.')}''',tray=True)

# ---------- zebra ----------
page('zebra.html','Zebra Blinds Calgary & High River | Lumecrest','Custom zebra blinds in Calgary and High River. Sheer and solid bands for adjustable light and privacy, in light-filtering and room-darkening fabrics.',f'''
<section class="ph"><div><h1>Zebra blinds</h1><p class="lead">Two layers of sheer and solid bands. Slide them past each other to go from open view to privacy without raising the blind.</p><div class="acts"><a class="btn" href="quote.html?type=zebra">Get a quote</a><a class="btn line" href="#fabrics">See fabrics</a></div></div>{img('zebra-wide','White zebra blinds in a living room with a lake view',744,474,'')}</section>
<section class="band"><h2>One blind, three settings</h2><div class="cols states"><figure>{img('zebra-open','Zebra blind with its sheer bands lined up',507,1024)}<h3>Open view</h3><p>Sheer bands line up for the most daylight and view.</p></figure><figure>{img('zebra-filtered','Zebra blind with its bands partly overlapping',505,1024)}<h3>Filtered light</h3><p>Bands partly overlap to soften the sun and cut glare.</p></figure><figure>{img('zebra-privacy','Zebra blind fully closed',508,1024)}<h3>Privacy</h3><p>Solid bands cover the sheer ones to block the view in.</p></figure></div><p class="note">Privacy and darkness depend on the fabric, the band position and light around the edges. <a href="index.html">Try the bands on a live blind</a>.</p></section>
<section class="band cream"><h2>Hardware and control</h2><div class="cols hw"><figure>{img('hw-headrail','Zebra blind with a rounded open headrail',294,172)}<h3>Open headrail</h3><p>A clean, minimal finish.</p></figure><figure>{img('hw-cassette','Zebra blind with a cassette cover',316,171)}<h3>Cassette and valance</h3><p>Hides the roll. Aluminium or fabric-wrapped.</p></figure><figure>{img('hw-rail','Flat bottom rail on a zebra blind',311,139)}<h3>Bottom rail</h3><p>Flat, or wrapped to match the fabric.</p></figure></div><p class="note">Cordless and motorized control are available on compatible fabrics and sizes.</p></section>
{library('Zebra',ZEBRA,[(x,x) for x in('Light filtering','Room darkening')],'Nine series, from plain matte to botanical prints.')}''',tray=True)

# ---------- measuring ----------
def dia(inside):
    T='font-family="Figtree,sans-serif" font-size="17" fill="#14241e"'
    base='<rect width="480" height="400" fill="#efe6d5"/><rect x="100" y="70" width="280" height="270" fill="#fff"/><rect x="125" y="95" width="230" height="220" fill="#b9d3d0"/><path d="M125 250q60-40 115-12t115-18v95H125z" fill="#7d9b7c"/><path d="M240 95v220M125 205h230" stroke="#fff" stroke-width="8"/>'
    if inside: x='<g stroke="#a8700c" stroke-width="3" fill="none"><path d="M127 112H353M127 190H353M127 298H353"/></g><g stroke="#082d22" stroke-width="3" stroke-dasharray="7 5" fill="none"><path d="M145 97V313M225 97V313M335 97V313"/></g>'+f'<text x="240" y="50" text-anchor="middle" {T}>Width: top, middle, bottom</text><text x="240" y="374" text-anchor="middle" {T}>Height: left, centre, right (dashed)</text>'; l='Measure width at three heights and height at three points inside the recess'
    else: x='<rect x="72" y="52" width="336" height="302" fill="#cdb99b" fill-opacity=".55" stroke="#8b7554" stroke-width="2"/><g stroke="#a8700c" stroke-width="3"><path d="M72 30H408M72 22v16M408 22v16"/></g><g stroke="#082d22" stroke-width="3"><path d="M436 52V354M428 52h16M428 354h16"/></g>'+f'<text x="240" y="20" text-anchor="middle" {T}>Finished width</text><text transform="translate(464 203) rotate(-90)" text-anchor="middle" {T}>Finished height</text>'; l='Measure the full area the blind should cover, beyond the trim'
    return f'<div class="dia"><svg viewBox="0 0 480 400" role="img" aria-label="{l}">{base}{x}</svg></div>'
page('measuring.html','How to Measure for Blinds | Lumecrest Window Coverings','Measure your windows for inside-mount or outside-mount blinds in a few minutes, and learn how to clean and care for them.',f'''
<section class="band green"><h1>How to measure for blinds</h1><p class="lead">Use a steel tape and measure each window on its own, in inches to the nearest 1/8". Write width first, then height. Don’t subtract anything; we work out the clearances.</p></section>
<section class="band"><div class="split">{dia(1)}<div><h2>Inside mount</h2><p class="lead">The blind sits within the window recess for a clean, built-in look.</p><dl class="facts"><div><dt>Width</dt><dd>Measure the top, middle and bottom. Note all three and mark the smallest.</dd></div><div><dt>Height</dt><dd>Measure the left, centre and right. Note all three.</dd></div><div><dt>Depth</dt><dd>Measure the shallowest flat part of the recess, past any handles or trim.</dd></div></dl></div></div></section>
<section class="band cream"><div class="split"><div><h2>Outside mount</h2><p class="lead">The blind covers the opening and the trim, which helps limit light at the edges.</p><dl class="facts"><div><dt>Top position</dt><dd>Choose where the brackets will go. The surface needs to be flat and secure.</dd></div><div><dt>Finished width</dt><dd>Measure the full width you want covered, left edge to right edge.</dd></div><div><dt>Finished height</dt><dd>Measure from the top position down to the sill or lower edge.</dd></div></dl></div><div style="order:0">{dia(0)}</div></div></section>
<section class="band"><h2>Before you send the sizes</h2><div class="cols"><div><h3>Look for obstacles</h3><p>Handles, locks, cranks, screens, sensors, tile, radiators and uneven trim can all get in the way.</p></div><div><h3>Measure every window</h3><p>Windows that look the same can still differ by a fraction of an inch.</p></div><div><h3>Ask if you’re unsure</h3><p>Correct sizes matter, because each blind is custom made. Call <a href="{tel(PHONE)}">{PHONE}</a> before you order.</p></div></div></section>
<section class="band green"><div class="split"><div><h2>Caring for your blinds</h2><dl class="facts"><div><dt>Dust often</dt><dd>Use a soft duster or a gentle vacuum attachment.</dd></div><div><dt>Go easy on water</dt><dd>Avoid soaking, harsh chemicals and abrasive tools.</dd></div><div><dt>Check before spot-cleaning</dt><dd>Not every fabric allows it. Ask us if the instructions are unclear.</dd></div><div><dt>Keep motors dry</dt><dd>Protect the electrical parts when you clean a motorized blind.</dd></div></dl></div>{img('fabric-rolls','Rolls of beige and grey woven fabric',485,233)}</div></section>''')

# ---------- quote ----------
page('quote.html','Get a Quote for Custom Blinds | Lumecrest, Calgary & High River','Request a personalized quote for custom honeycomb, roller or zebra blinds in Calgary and High River. Rough window sizes are enough to start.',f'''
<section class="band green"><h1>Get a quote</h1><p class="lead">Fill in what you know. Rough sizes are fine, and we confirm everything before you order.</p></section>
<section class="band"><div class="qf"><form id="quote" data-to="{EMAIL}"><h2>About you</h2><div class="row"><label class="fl">Name<input name="name" id="name" autocomplete="name" required></label><label class="fl">Phone<input name="phone" id="phone" type="tel" autocomplete="tel" required></label><label class="fl">Email (optional)<input name="email" id="email" type="email" autocomplete="email"></label><label class="fl">Location<select name="place" id="place"><option>Calgary</option><option>High River</option><option>Somewhere nearby</option></select></label></div>
<h2>Your blinds</h2><div class="row"><label class="fl">Blind type<select name="type" id="type"><option>Not sure yet</option><option>Honeycomb</option><option>Roller</option><option>Zebra</option><option>A mix</option></select></label><label class="fl">Control<select name="control" id="control"><option>Not sure yet</option><option>Cordless</option><option>Motorized</option></select></label></div>
<h2>Your windows</h2><div id="wins"></div><template id="wintpl"><div class="win"><label class="fl">Room<input placeholder="Living room"></label><label class="fl">Width (in)<input></label><label class="fl">Height (in)<input></label><label class="fl">Mount<select><option>Not sure</option><option>Inside mount</option><option>Outside mount</option></select></label><button type="button" aria-label="Remove this window">×</button></div></template><button class="chip" type="button" id="addwin">Add another window</button>
<h2>Fabrics you like</h2><p id="noshort">None saved yet. Browse <a href="honeycomb.html#fabrics">honeycomb</a>, <a href="roller.html#fabrics">roller</a> or <a href="zebra.html#fabrics">zebra</a> fabrics and tap + on the ones you like, or skip this.</p><ul class="sl2" id="short"></ul>
<h2>Anything else?</h2><label class="fl">Notes<textarea name="notes" id="notes" rows="4"></textarea></label>
<div class="acts"><button class="btn dark">Continue to email</button></div><p class="note">This opens your email app with the request filled in. Press send there to reach us.</p>
<div class="done" id="done" hidden role="status"><h3>Your request is ready to send</h3><p>If your email app didn’t open, copy this and email it to <a href="mailto:{EMAIL}">{EMAIL}</a>, or call us.</p><pre id="msg"></pre><button class="btn dark" type="button" id="copy">Copy the request</button></div></form>
<aside><h2>Prefer to talk?</h2><a href="{tel(PHONE)}">{PHONE}</a><a href="{tel(PHONE2)}">{PHONE2}</a><a class="m" href="mailto:{EMAIL}">{EMAIL}</a><p>High River, Alberta. Serving High River and Calgary.</p><p>Your quote will confirm lead time, delivery, payment terms and any installation fee.</p></aside></div></section>''',cta=False)
print('built')
