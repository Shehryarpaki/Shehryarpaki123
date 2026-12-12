#!/usr/bin/env python3
"""Builds Instagram slides (1080x1350) as HTML; render with render.js."""
import json, pathlib, html
D = pathlib.Path(__file__).parent
SH = 'shots/'
HANDLE = '@yourwebsite.pk'

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=JetBrains+Mono:wght@500;700&display=block');
*{box-sizing:border-box;margin:0;padding:0}
body{background:#333}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Bricolage Grotesque',sans-serif;color:#15120f;background:#f1ebe1;margin-bottom:20px}
.s.dk{background:#15120f;color:#f1ebe1}
.s.or{background:#ff5a1f;color:#15120f}
.bar{position:absolute;top:56px;left:72px;right:72px;height:64px;border-radius:32px;display:flex;align-items:center;gap:16px;padding:0 28px;font:500 24px 'JetBrains Mono',monospace;letter-spacing:-.01em;background:rgba(21,18,15,.07)}
.dk .bar{background:rgba(241,235,225,.08)}
.or .bar{background:rgba(21,18,15,.1)}
.bar i{width:14px;height:14px;border-radius:50%;background:#ff5a1f;flex:none}
.or .bar i{background:#15120f}
.bar b{font-weight:700}
.bar .n{margin-left:auto;opacity:.55}
.foot{position:absolute;bottom:52px;left:72px;right:72px;display:flex;justify-content:space-between;font:500 22px 'JetBrains Mono',monospace;opacity:.6}
.pad{position:absolute;left:120px;right:120px;top:190px;bottom:140px;display:flex;flex-direction:column}
h1{font-weight:800;font-size:132px;line-height:.9;letter-spacing:-.045em}
h2{font-weight:800;font-size:92px;line-height:.92;letter-spacing:-.035em}
h3{font-weight:800;font-size:64px;line-height:.95;letter-spacing:-.03em}
p.lead{font-size:40px;line-height:1.25;font-weight:500;letter-spacing:-.01em;max-width:20ch}
p.body{font-size:38px;line-height:1.3;font-weight:450;max-width:22ch;opacity:.85}
.k{font:700 24px 'JetBrains Mono',monospace;letter-spacing:.06em;text-transform:uppercase;color:#ff5a1f}
.or .k{color:#15120f}
.hl{color:#ff5a1f}
.or .hl{color:#f1ebe1}
.big{font-weight:800;font-size:300px;line-height:.8;letter-spacing:-.06em}
.phone{position:absolute;background:#0c0b0a;border-radius:58px;padding:13px;box-shadow:0 40px 80px -30px rgba(0,0,0,.55),0 0 0 2px rgba(255,255,255,.06) inset}
.phone img{display:block;width:100%;border-radius:46px}
.phone:after{content:"";position:absolute;top:24px;left:50%;width:96px;height:28px;margin-left:-48px;border-radius:20px;background:#0c0b0a}
.tag{position:absolute;font:500 21px/1.35 'JetBrains Mono',monospace;max-width:420px}
.tag b{display:block;font:800 40px/1 'Bricolage Grotesque';letter-spacing:-.02em;margin-bottom:8px}
ol.rec{list-style:none;counter-reset:r;display:grid;gap:26px;margin-top:48px}
ol.rec li{counter-increment:r;display:grid;grid-template-columns:76px 1fr;font-size:42px;font-weight:600;line-height:1.15;letter-spacing:-.015em}
.or ol.rec li:before{color:#15120f!important}
ol.rec li:before{content:counter(r,decimal-leading-zero);font:700 26px 'JetBrains Mono';color:#ff5a1f;padding-top:10px}
.cta{margin-top:auto;display:inline-flex;align-self:flex-start;align-items:center;gap:18px;background:#15120f;color:#f1ebe1;border-radius:999px;padding:26px 40px;font-weight:700;font-size:40px}
.dk .cta{background:#ff5a1f;color:#15120f}
.cta span{font:700 30px 'JetBrains Mono';background:#ff5a1f;color:#15120f;padding:6px 16px;border-radius:12px}
.dk .cta span{background:#15120f;color:#ff5a1f}
.chip{display:inline-block;font:700 22px 'JetBrains Mono';letter-spacing:.04em;text-transform:uppercase;border:2px solid currentColor;border-radius:999px;padding:10px 20px}
.grid3{position:absolute;left:0;right:0;bottom:-90px;height:760px}
"""

def bar(path, n, tot):
    return f'<div class="bar"><i></i><span>yourwebsite.pk<b>/{path}</b></span><span class="n">{n}/{tot}</span></div>'
def foot(left='Concept work shown as samples'):
    return f'<div class="foot"><span>{HANDLE}</span><span>{left}</span></div>'
def phone(img, left, top, w, rot=0, z=1):
    return f'<div class="phone" style="left:{left}px;top:{top}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}"><img src="{SH}{img}"></div>'

def slide(cls, path, n, tot, inner, footl='Lahore · websites that take orders'):
    return f'<section class="s {cls}">{bar(path,n,tot)}{inner}{foot(footl)}</section>'

posts = {}

# ---------- P1  Instagram is not a website ----------
T = 8; P = 'why'
posts['p1-instagram-is-not-a-website'] = [
 slide('dk', P, 1, T, f'''<div class="pad"><p class="k">For Lahore businesses</p><h1 style="margin-top:40px">Instagram<br>is not a<br><span class="hl">website.</span></h1><p class="lead" style="margin-top:56px;opacity:.8">Why customers still look for one before they message you.</p></div>
   {phone('hifsa-khan-hero.jpg', 690, 760, 330, 8)}'''),
 slide('', P, 2, T, '''<div class="pad"><h2>She searched<br>“bridal salon<br>DHA Lahore”.</h2><p class="body" style="margin-top:60px">Google showed her websites, a map and reviews. Not your reels. If you have no site, she books whoever does.</p></div>'''),
 slide('', P, 3, T, '''<div class="pad"><p class="k">Problem 1</p><h2 style="margin-top:28px">The same<br>question,<br>40 times<br>a day.</h2><p class="body" style="margin-top:60px">“Price?” “Menu?” “Location?” A website answers it once, for everyone, at 3am too.</p></div>'''),
 slide('', P, 4, T, '''<div class="pad"><p class="k">Problem 2</p><h2 style="margin-top:28px">Google can’t<br>read your<br>highlights.</h2><p class="body" style="margin-top:60px">Search ranks websites with your name, area, hours and prices written properly. A highlight called “Rates” doesn’t count.</p></div>'''),
 slide('', P, 5, T, f'''<div class="pad"><p class="k">Problem 3</p><h2 style="margin-top:28px">Trust comes<br>before the<br>first message.</h2><p class="body" style="margin-top:60px;max-width:15ch">A real site with your menu and address says “we’re serious” before anyone types hello.</p></div>
   {phone('castello-banquet-hero.jpg', 650, 640, 340, -6)}'''),
 slide('dk', P, 6, T, f'''<div class="pad"><p class="k">And the good part</p><h2 style="margin-top:28px">Orders still<br>land on your<br><span class="hl">WhatsApp.</span></h2><p class="body" style="margin-top:48px;max-width:14ch">Customers pick, see the total, slide, and the order arrives typed out.</p></div>
   {phone('wah-g-wah-caterers-plan.jpg', 640, 560, 360, 5)}'''),
 slide('', P, 7, T, '''<div class="pad"><h3>Why you need a website, even with 20k followers</h3><ol class="rec"><li>People Google you before they DM you</li><li>It answers price, menu and location once</li><li>Google ranks sites, not highlights</li><li>It looks established on day one</li><li>Orders still come to WhatsApp</li></ol></div>''', 'Save this for later'),
 slide('or', P, 8, T, '''<div class="pad"><p class="k">Your turn</p><h2 style="margin-top:28px">See your<br>website<br>before you<br>pay for it.</h2><p class="body" style="margin-top:40px;max-width:19ch">We design a free concept of your business first. You only pay if you want it live.</p><div class="cta">DM us <span>SITE</span></div></div>''', 'Lahore · Rs 50,000 flat'),
]

# ---------- P2  What Rs 50,000 gets you ----------
T = 8; P = 'pricing'
posts['p2-what-50000-gets-you'] = [
 slide('or', P, 1, T, '''<div class="pad"><p class="k">One price. No surprises.</p><div class="big" style="margin-top:70px">Rs<br>50k</div><p class="lead" style="margin-top:60px;max-width:17ch">What one website from us actually includes.</p></div>''', 'Lahore · Rs 50,000 flat'),
 slide('', P, 2, T, f'''<div class="pad"><p class="k">01</p><h2 style="margin-top:28px">Designed for<br>your brand.<br>Not a template.</h2><p class="body" style="margin-top:40px;max-width:15ch">Your colours, your logo, your food or work up front.</p></div>
   {phone('dessert-directory-hero.jpg', 610, 700, 290, -7)}{phone('the-sweet-factory-hero.jpg', 790, 620, 290, 6, 2)}'''),
 slide('', P, 3, T, '''<div class="pad"><p class="k">02</p><h2 style="margin-top:28px">Fast on<br>a 4-year-old<br>phone.</h2><p class="body" style="margin-top:60px">Most of your customers are on a budget Vivo or Samsung, not an iPhone. Every site is tested on a slow phone before it goes live.</p></div>'''),
 slide('dk', P, 4, T, f'''<div class="pad"><p class="k">03</p><h2 style="margin-top:28px">Orders and<br>bookings on<br><span class="hl">WhatsApp.</span></h2><p class="body" style="margin-top:40px;max-width:14ch">Menu, quantities, live total, a printed receipt, then one slide to send it.</p></div>
   {phone('dessert-directory-plan.jpg', 650, 560, 350, 5)}'''),
 slide('', P, 5, T, '''<div class="pad"><p class="k">04</p><h2 style="margin-top:28px">Set up<br>for Google.</h2><p class="body" style="margin-top:60px">Your name, area, timings and phone are written the way Google reads them, so you can show up when people search nearby.</p></div>'''),
 slide('', P, 6, T, '''<div class="pad"><p class="k">05</p><h2 style="margin-top:28px">Your own<br><span class="hl">.pk</span> domain,<br>free.</h2><p class="body" style="margin-top:60px">yourbrand.pk instead of a link nobody remembers. Put it on your cards, boxes and shop front.</p></div>'''),
 slide('', P, 7, T, '''<div class="pad"><h3>Rs 50,000 includes</h3><ol class="rec"><li>A custom design for your brand</li><li>Fast on old and budget phones</li><li>Orders and bookings on WhatsApp</li><li>Set up for Google search</li><li>A free .pk domain</li></ol></div>''', 'Save this for later'),
 slide('dk', P, 8, T, '''<div class="pad"><p class="k">Next step</p><h2 style="margin-top:28px">Want to see<br>yours first?</h2><p class="body" style="margin-top:40px;max-width:19ch">Send your Instagram. We send back a free concept of your website.</p><div class="cta">DM us <span>SITE</span></div></div>''', 'Lahore · Rs 50,000 flat'),
]

# ---------- P3  How it works ----------
T = 6; P = 'how-it-works'
posts['p3-how-it-works'] = [
 slide('dk', P, 1, T, '''<div class="pad"><p class="k">4 steps</p><h1 style="margin-top:40px">From your<br>Instagram<br>to <span class="hl">your.pk</span></h1><p class="lead" style="margin-top:56px;opacity:.8">How getting a website with us works.</p></div>'''),
 slide('', P, 2, T, '''<div class="pad"><div class="big hl">1</div><h2 style="margin-top:40px">Send us your<br>Instagram.</h2><p class="body" style="margin-top:40px">That’s all we need to start: your photos, menu or services, and your area.</p></div>'''),
 slide('', P, 3, T, f'''<div class="pad"><div class="big hl">2</div><h2 style="margin-top:40px">We design a<br>free concept.</h2><p class="body" style="margin-top:40px;max-width:15ch">A working website you can open on your phone. No payment yet.</p></div>
   {phone('cafe-aylanto-hero.jpg', 660, 640, 320, 6)}'''),
 slide('', P, 4, T, '''<div class="pad"><div class="big hl">3</div><h2 style="margin-top:40px">You like it?<br>Rs 50,000.</h2><p class="body" style="margin-top:40px">We change what you want changed first. You pay once, when you’re happy with it.</p></div>'''),
 slide('', P, 5, T, '''<div class="pad"><div class="big hl">4</div><h2 style="margin-top:40px">Live on<br>your .pk<br>domain.</h2><p class="body" style="margin-top:40px">Put the link in your bio, on your boxes and on Google Maps. Orders come to WhatsApp.</p></div>'''),
 slide('or', P, 6, T, '''<div class="pad"><h3>The whole process</h3><ol class="rec"><li>Send your Instagram</li><li>Free concept, built for you</li><li>Pay Rs 50,000 only if you like it</li><li>Live on your .pk domain</li></ol><div class="cta" style="margin-top:auto">DM us <span>SITE</span></div></div>''', 'Lahore · Rs 50,000 flat'),
]

# ---------- P4-P8 showcases ----------
SHOW = [
 ('p4-caterers-and-banquets', 'caterers', 'Caterers<br>& banquet<br>halls', 'Guests, menu, per-head total, then straight to WhatsApp.',
  [('wah-g-wah-caterers','Wah G Wah Caterers','Mughal feast theme. Guests and per-head menu priced live.'),
   ('castello-banquet','Castello Banquet','Wine and gold. Packages priced per guest.'),
   ('ziafat','Ziafat','Buffet pricing for adults and kids, by lunch or dinner.')]),
 ('p5-salons-and-bridal', 'salons', 'Salons<br>& bridal<br>studios', 'Brides build their look and see the total before they message.',
  [('hifsa-khan','Hifsa Khan Salon','Dark editorial. Services priced as she picks.'),
   ('iram-asif','Iram Asif','Wedding looks by event: mehndi, barat, walima.'),
   ('allenora-annie','Allenora Annie','Blush and soft serif. Bridal packages up front.')]),
 ('p6-sweets-and-cafes', 'cafes', 'Sweet shops<br>& cafés', 'Fill the box or plan the table. The receipt prints itself.',
  [('dessert-directory','Dessert Directory','An index-book style menu. Build a dessert tray.'),
   ('the-sweet-factory','The Sweet Factory','Retro factory label. Load up the tray.'),
   ('cafe-aylanto','Café Aylanto','Plan dinner for the table, then reserve.')]),
 ('p7-padel-and-sports', 'padel', 'Padel courts<br>& sports<br>arenas', 'Players pick hours and extras, then book on WhatsApp.',
  [('prime-padel-haus','Prime Padel Haus','Court nights priced by the hour, with rackets and balls.'),
   ('padel-arena','Padel Arena','Night-match theme. Book a court night.'),
   ('sportsvilla-360','Sportsvilla 360','Cricket, futsal and padel in one place.')]),
 ('p8-car-care', 'car-care', 'Car detailing<br>& car care', 'Owners spec the treatment and see the price, not “DM for rates”.',
  [('prestige-detailing','Prestige Detailing','Ceramic, PPF and interior. Priced per car.'),
   ('shine-care','Shine Care','“We come to you” washing, booked from the driveway.')]),
]
for slug, path, title, sub, sites in SHOW:
    T = 2 + 2*len(sites) + 1
    sl = [slide('dk', path, 1, T, f'''<div class="pad"><p class="k">Website concepts</p><h1 style="margin-top:40px;font-size:118px">{title}</h1><p class="lead" style="margin-top:50px;opacity:.8;max-width:15ch">{sub}</p></div>
        {phone(sites[0][0]+'-hero.jpg', 650, 610, 330, 7)}''', 'Concepts · not affiliated with the brands')]
    sl.append(slide('', path, 2, T, f'''<div class="pad"><h2>Every one of<br>these takes<br>orders.</h2><p class="body" style="margin-top:50px">These are concept redesigns we made for real Lahore {path.replace('-',' ')} businesses, to show what their site could be. Swipe.</p><p class="chip" style="margin-top:auto">Concepts · not official sites</p></div>''', 'Concepts · not affiliated with the brands'))
    n = 3
    for s, name, note in sites:
        sl.append(slide('', path, n, T, f'''{phone(s+'-hero.jpg', 120, 200, 400, -3)}{phone(s+'-pick.jpg', 560, 300, 400, 3)}
           <div class="tag" style="left:120px;bottom:120px;max-width:840px"><b>{html.escape(name)}</b>{html.escape(note)} <span style="opacity:.6">Concept, not affiliated.</span></div>''', ''))
        n += 1
        sl.append(slide('dk', path, n, T, f'''{phone(s+'-plan.jpg', 330, 190, 420, 0)}
           <div class="tag" style="left:96px;top:250px;max-width:220px;color:#ff5a1f"><b style="color:#f1ebe1">Live total</b>updates as they tap</div>
           <div class="tag" style="right:72px;top:820px;max-width:230px;text-align:right;color:#ff5a1f"><b style="color:#f1ebe1">Receipt</b>prints, then slide to WhatsApp</div>''', 'Concept · not affiliated'))
        n += 1
    sl.append(slide('or', path, n, T, '''<div class="pad"><p class="k">Your business next</p><h2 style="margin-top:28px">Want a free<br>concept of<br>yours?</h2><p class="body" style="margin-top:40px;max-width:19ch">Send your Instagram. We design it first. Rs 50,000 only if you want it live.</p><div class="cta">DM us <span>SITE</span></div></div>''', 'Lahore · Rs 50,000 flat'))
    posts[slug] = sl

for k, v in posts.items():
    (D / f'{k}.html').write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(v)}</body></html>')
print(json.dumps({k: len(v) for k, v in posts.items()}))
